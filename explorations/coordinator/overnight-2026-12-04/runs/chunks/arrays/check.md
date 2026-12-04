<!-- The checker's report for the re-sort chunk "arrays" (27 entries of FACTS, F-159 merged into F-229): for each entry its fidelity to the record at b621bf97a and to the sources, the cold reader's answers against the source meaning, the re-sort's coverage and rule checks, and what the new text adds, each failure classed. Nothing was run; every settlement is a read of the code, a test, a row, a report or the history. -->

# The chunk "arrays": the check

Sources read: `plan.md`, `assessment.md`, `proposals.md`, `proposals.apply` (its lines equal `clean.txt`'s), `proposals.rewrite`, `repoint.md`, `concepts.md`, `cold-read.md`; each entry at the base (`FACTS.md` at `b621bf97a`); the report sections that the entries cite, where a change or a reader's question turns on them; the library's apis and components, the tests and the ledger rows named below; and, for live citations, `git grep -w F-N` over `.claude/`, the tests, `PLAN.md`, `review-queue.md`, `BOOT.md`, `POSITIONS.md`, the ledger and `tools/`.

Classes: **fidelity** (the text says more or less than its source), **wording**, **concept** (a term the reader lacked; where it belongs), **uncertain fidelity** (settled here where a read settles it), and the re-sort's **coverage** and **rule**. A finding of class rule is owed to the fix round.

## Across the chunk

- **No entry outside the chunk is written.** `proposals.apply` holds the 26 lines of the chunk and `merge F-159 into F-229`; F-151 is untouched.
- **Receiver and giver.** F-90 keeps, word for word as `proposals.md` quotes it, "`QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's present rule; `tests/NumberOrderListDeclarations.fss` checks it." (for F-131, chunk integers). F-92 takes F-421's claim 1 with its section, source, test and report; F-421 is unchanged.
- **Cross-chunk dependence for the judge.** F-81's claim 7 (`__bigOperator2`'s cast to `O0`) is removed because F-85 (chunk inference) states it in its opening. That removal is safe only while F-85 keeps the sentence.
- **Rows rewritten** (`proposals.rewrite`): R-416, R-729, R-1079. Each cuts only its `F-N` (R-416 also `F-155`, as the rule asks). Lengths: 1,161, 1,112 and 1,107 characters; notes 686, 635 and 689. All within 1,200 and 700. Their line citations fail against the tree (rule, below).
- **Rows to close**, listed: R-298, R-299 (`POSITIVE-VERIFIED`). Agreed.
- **`repoint.md`.** One line, F-245's "the library's known fixes clear 54 (F-276)". It offers two targets ("cut the pointer, or (F-276's history)") where the rule asks for one. **Rule**: write one; "cut" fits, since F-276 no longer names the known fixes and no entry holds them.
- **Questions for the curator.** Neither is his to answer. Question 2 (F-249's condition) is a fact, settled from its source below. Question 1 (`MatchFailure`) is a sorting question that the re-sort's rule settles (F-84, rule).
- **Live citations checked**, none broken: key.md:258 cites F-81 for "its distance stage finds no overloading error in the library", which the new F-81 still states; PLAN item 45 and review-queue item 39 cite F-93's counted default, still stated; review-queue item 222 cites F-133 for `trait Range[\I\]`, which neither the old nor the new F-133 states (no change); BOOT.md:30 cites F-157's 58 to 63, still stated; PLAN:120, :134 cite F-264's casts, still stated; PLAN:121, :476 cite F-229's plain array at other element types, still stated; F-265 cites F-84 for the unbounded result-only parameters, still stated; F-259 cites F-276 for the top-level `||`, still stated. No live file cites F-159, F-82's mapped reverse, F-90's moved claims, F-91's claim 4 or the removed claims of F-276 and F-278 but F-245 (above).

## The entries

### F-81
- Fidelity: pass. "which finds no overloading error in the library (F-245)" became "which finds no error in the library (F-53, the distance)": F-53 gives the distance as 0, so "no error" holds. Claims 5 and 6 (map's cut) and 7 (against the map; F-85 holds it, see above) removed; no live file needs them.
- Comprehension: the reader found "two functional methods with `self` at different positions have no meet" false as written, since their domains meet at `(String, String)`, and saw two different reasons in two sentences. The source (`rung-library-meets/REPORT.md` section 1) says they "satisfy neither the Subtype nor the Incompatibility Rule, and the text admits no meet for them (`Specification/advanced/overloading.tex:517-523`)". One reason serves both sentences. "Inside one type" means the methods that one type provides, inherited ones included (`Maybe`, below `Condition` and `ZeroIndexed`, is one of the repaired pairs).
- **wording**: "`String`'s juxtaposition is three top-level operators, since the specification admits no declaration on the meet of two functional methods with `self` at different positions. `String`'s `||`, `|||`, `//` and `///` are three top-level operators each for the same reason: as functional methods they paired `(a:Any, self)` with `(self, b:Any)` (F-276, the four families' declarations)." The present tense "their pair ... has the shape" also reads as if the current declarations were that pair. For the opening: "every Meet Rule pair of methods that one type provides, inherited ones included".

### F-82
- Fidelity: pass. Claim 4 is at F-133 with its test (copied) and its corrected report section.
- Comprehension: "Their declared types" is ambiguous (the reader could not tell meets from all the range types' methods). The source's slips are the range types' declared types.
- **wording**: "The range types' declared types match what their bodies answer."
- **concept**: `Indexed`'s three subscripts (by an index, by a range, and the third) and `CAP` (the spelled name of ∩, as `SQCAP` of ⊓). Home: `library.md` for the subscripts; the core's "Fortress as a language" for the spelled operator names.

### F-83
- Fidelity: pass. Claim 7 is now in R-609's words ("counting back from `b` in steps of `c`"), checked against the row. The new opening's "and `FlatString.fss`" holds (the object `FlatString`). `tests/StringPieces.fss` asserts `left` and `right` (`:35-36`, `:60-61`). Claims 1 and 2 removed: the distance is 0 everywhere (F-53), and the repair's form decides nothing.
- Comprehension: the reader could not tell whether R-609 is a string bug only. R-609 shows it on lists and arrays too ("`<|a,b,c,d,e,f|>[:3:2]` is `<|b, d|>`"; "String inherits the completion"). "`l`" is undefined; R-609 calls it "the left end of the axis".
- **wording**: "A string's implicit strided subscript `[:b:c]`, as an array's or a list's, is completed by counting back from `b` in steps of `c`, not from the axis's left end (R-609, ...)".
- **rule**: "(F-259)" carries no words on what it holds: give it a few ("(F-259, the api's header)" or what F-259 holds for this sentence).

### F-84
- Fidelity: pass. "By the foundations review's ruling, that form does not bind the one library" is the ruling of `reviews/foundations/judgement.md` section 3, "The prelude question" ("It does not bind: the later L1 word contradicts it ... Walk cannot evaluate `Zilch`"; default "keep ... Not consequential"). It is marked as the review's, not the curator's. `MatchFailure extends UncheckedException` holds (`Library/FortressLibrary.fsi:1272`). Claims 5 and 6 removed (against the map) with claim 2: sound, no live file cites them.
- Comprehension: the reader could not tell whether a review's ruling binds a worker, nor which document "the 2012 Types chapter" is. Nor why `MatchFailure` is here.
- **concept**: what a review's ruling recorded in FACTS (and a worker's choice, F-93) means for later work: whether a worker follows it, and where he asks. Home: the `fortress-repo` core, "The record".
- **wording**: name the chapter's file, which the judgement cites: "the 2012 Types chapter (`Documentation/Specification/Prose/Language/types.tick`)".
- **rule**: claim 4 (`MatchFailure` unchecked) is on another subject, "the library: exceptions", which no entry owns (plan.md). By "Where a claim goes", a claim on a subject with no owner goes to a new entry, or is removed if it changes no decision. It may not stay in F-84 because the assessment kept it, and the curator is not the one to ask. Decide by the test: if it changes a decision (whether code that can raise `MatchFailure` declares it in a `throws` clause), a new entry through a split folder; else remove it.

### F-89
- Fidelity: pass. The evidence is fixed and checked: `tests/RangeKindBodies.fss:91-92` asserts `#0`, `tests/RangeDeclarations.fss:114-118` asserts `#(0,3)`, and no test asserts `#(0,n,m)`.
- Comprehension: the reader lacked the range kinds (left, right, full, compact, bounded), `FORWARD_CMP`, and "the rung's skeptic". The opening "have bounded kinds" read two ways.
- **concept**: the range kinds and their comparisons, `CMP` and `FORWARD_CMP`. Home: `library.md` (also F-91, F-133).
- **wording**: opening, "The one library's left, right and full ranges of rank 2 and 3 extend `BoundedRange`, through `BoundedRange2D` and `BoundedRange3D`." Evidence, without the process word: "no test asserts `#(0,n,m)`; it was measured in the rung's review (report section 8)".

### F-90
- Fidelity: pass. The cut of "once a tuple typed `((), ())`" loses no decision; "typed `()`" stays. The status words are cut, and the pointer to F-53 is mended. Not copying claim 9 to F-133 against the map is sound by the test.
- **rule**: the body restates the opening: "The compiled checker accepts them: the distance has no site in them". Write: "The distance stage finds no site in them (F-53, the distance)."
- Comprehension: the reader stumbled on the `QQ` sentence. Expected: it is kept only for F-131, and leaves at that chunk's landing. "P-54's present rule" reads as interim with nothing to say what follows.
- **wording**: "P-54's rule until the switch-over (P-54 gives the rule after it)".
- **concept** (for F-131's chunk, integers): `QQ`'s +∞, −∞ and 0/0. Home: the short orientation's numbers.

### F-91
- Fidelity: pass. Claim 4 removed against the map. P-56 holds it whole with its five tests, and the narrowing work of F-91 does not decide by it. `rung-range-kinds/REPORT.md` section 1 places the `(:)` methods outside `narrowToRange`'s checks. The added words hold: `Library/RangeInternals.fsi`, and P-52 "corner by corner".
- Comprehension: the reader lacked `narrowToRange`, and could not tell which pair "the meet with an `OpenRange`" resolves. The source: "the kind's `narrowToRange(other: Range[\…\])` ... against the generic `narrowToRange(other: OpenRange[\I\])` ... Each of the nine kinds therefore declares `narrowToRange(other: OpenRange[\…\])` at its own type".
- **wording**: "Each kind also declares `narrowToRange` over an `OpenRange`, the meet of its own `narrowToRange` and the generic one over an `OpenRange`, which the compiled checker requires."
- **concept**: `narrowToRange` (also F-279's slices) and the range kinds (as F-89). Home: `library.md`.

### F-92
- Fidelity: pass for the giver's claim. The join at "Unordered deciding elements give `false`, or `Unordered` for `CMP`" repeats nothing.
- **rule** (opening): "declares the order of pairs and triples over elements bounded by `StandardPartialOrder`, and `CMP` and `LEXICO` on the comparison values as the specification gives them" is two claims. The second carries a conformance ("as the specification gives them") that the first does not share. The assessment's difference 7 asked for one claim or a new entry. A one-claim opening: "The one library declares the order on pairs and triples, and on the comparison values, by `<`, `CMP` and `LEXICO`." The bound and the conformance go to the body.
- **rule** (an unmarked worker's choice): the bound is built "at the default of `explorations/reviews/tuple-comparisons-judgement.md`, way 1b, on the curator's standing go, listed for his review" (`rung-tuple-orders/REPORT.md` section 1), and review-queue item 213 has it open again. The entry states it as a property. By "Where a claim goes" ("Read the claim's report section for a choice that the entry states as a property, and mark it"), add: "The bound is a worker's choice, built at the default of the tuple-comparisons judgement, way 1b (report section 1)."
- Comprehension: "an element of another type" lost its referent when the old "so" left the opening. The source's refusals are `()`, a function, a `Maybe` and a nested pair: element types that are not partial orders. "Operands declared with one type" is the source's `p: (ZZ32,RR64) = (1,2)`. "`LEXICO` at `Unordered`" does not say which side: the specification's table has `Unordered` on the left give `Unordered`, and a total comparison other than `EqualTo` give itself (`rung-tuple-orders` section 1.2). "A total comparison" leaves out `EqualTo`, which is one.
- **wording**: "Walk refuses at the call a tuple with an element whose type is not a partial order, as `()`, also where earlier elements decide, as `(1,()) < (2,())`." "Operands whose declared type fixes their element types, as `p: (ZZ32,RR64) = (1,2)`, convert and compare." "With `Unordered` on the right, `LEXICO` follows the specification's table: `LessThan` and `GreaterThan` give themselves, and `EqualTo` gives `Unordered`."

### F-93
- **fidelity / wording**: the opening "gives a generator's size by a counted default, which a type with its own `|self|` keeps" makes "which" the default, so it says that such a type keeps the default. The source says the reverse: "A type with its own `|self|` keeps it, because dispatch picks the most specific declaration" (`rung-generator-size/REPORT.md` section 1.1; the old text "A type with its own `|self|` keeps it"). The reader read it right by sense only.
- **rule**: the opening carries a limit, the exception. Opening: "The one library's `Generator` gives a generator's size by a counted default." Body: "A type that declares its own `|self|` keeps its own."
- Fidelity otherwise pass. The choice is marked, as settlement 3 gives it. The two added tests exist and are the rung's (report section 2). `RelationalPredicateCondition` is section 1.2's. "is `false` where it was `true`" is section 6's "holds -> fails".
- Comprehension: the reader could not parse "the default of the generator-size judgement, ways 1, 3 and 6", nor tell which report "report section 1" is, nor whether a worker's choice binds.
- **wording**: "built as the generator-size judgement recommends, its ways 1, 3 and 6, one for each of the three shapes (`reviews/generator-size-judgement.md`; the rung's report section 1)".
- **concept**: what "a worker's choice" means for later work (see F-84). Home: the `fortress-repo` core, "The record".

### F-276
- Fidelity: pass. Claims 3 and 4 removed (the map's cut). Claim 2 is now a pointer to F-249, which holds the route. R-342's words are checked: "The check runs only when walk analyses the library again".
- Comprehension: the reader could not tell what `tests/XXXFunctionalMethodMeetOperator.fss` records. Its comment: an object with two `||` from traits that exclude `String`, refused at load in the rules and not by walk (R-611).
- **wording**: "`tests/XXXFunctionalMethodMeetOperator.fss` (walk's missing meet check of symbolic operators, R-611)".

### F-278
- Fidelity: pass. Claim 3 removed (the map's cut); the opening's second claim is a body sentence.
- Comprehension: the reader saw a contradiction between "so a program's own `Index` is not it" and walk's refusal. The old text joined them with "though", which the split lost. The source: "The qualified name matters on the compiled path and in the desugarer's reading" (`rung-index-bound/SKEPTIC.md`, finding at line 48); under walk a program cannot declare a top-level `Index` at all. The reader could not tell whether R-805 is a defect or a rule.
- **wording**: "The compiled checker reads the library's trait by its qualified name, so it takes a program's own `Index` as another type; walk refuses a program's own top-level type named `Index` or `Indexed` as ambiguous with the library's, as it refuses any library type name ('Type name may refer to: Index, FortressLibrary.Index')." And "(R-805, a gap of the checker)", "(R-806, a gap of walk)", as the rows class them.

### F-119
- Fidelity: pass. The added `I extends Index` and "read in `Library/FortressLibrary.fsi`" hold (`.fsi:2874-2882`). The added sentence changes a decision (another index type).
- Comprehension: pass.

### F-133
- **fidelity**, settled by reading: the new opening "The one library's scalar ranges, plain, strided and mapped, are over `ZZ32` alone" claims more than its sources. P-77 and the old opening speak of scalar ranges. A mapped range is no range: `map` answers `SimpleMappedSeqIndexed[\ZZ32,G,ZZ32\]` (`Library/RangeInternals.fsi:515`, `:592`), whose elements are of any type `G`; only its index is `ZZ32`. A reader concludes that a mapped range's elements are `ZZ32`.
- **wording**: "The one library's scalar ranges are over `ZZ32` alone, plain and strided, and a mapped range is indexed by `ZZ32`." Or, if the fix round holds that this is two claims, keep the old opening and give the mapped reverse a new entry, as "Where a claim goes" says. Either way, `proposals.md` must state the departure.
- Comprehension: the mapped example `seq(0:6:2).map(...)` now sits after "the compiled checker refuses `seq(a:b:c)`". The reader rightly inferred it holds under walk only; the entry does not say so. The reader also lacked `Contains`, the `case` "guard", and "the full sequential ranges".
- **wording**: "Under walk, the full sequential ranges' `map` answers ..." (`tests/RangeDeclarations.fss` is a walk test). "a `case` with no comparison operator, whose clauses' values are typed by a type variable bounded by a `Contains` type ...".
- **concept**: `Contains` (listed in `concepts.md`); the range kinds, "full" and "sequential" among them (as F-89). Home: `library.md`.

### F-230
- Fidelity: pass. "since `fromCC` builds each by `UPLUS`" holds for map expressions too: `opr {|->...}` is written as a comprehension (`Library/IntMap.fss:722-733`). The added "limit, not a departure" sentence is settlement 4's, from the team's comments, and changes a decision (no row). Its evidence is corrected.
- Comprehension: the reader could not tell whether "a limit, not a departure" means "leave it" or "fix it".
- **concept**: the record's limit, departure and defect, and what each asks of a worker (a row, or none). Home: the `fortress-repo` core, "The record" (also F-156).

### F-249
- Fidelity: pass. Question 2 is settled by its source, `perf-probes/symbolic-operators/REPORT.md` section 2.4. "A program that imports only the prelude" there is a program that imports nothing, as against `FortressLibrary` itself, which "imports FlatString's api, which declares it" and so reaches `FlatString`'s own `||` directly. "A program that imports no api" is faithful, and no question for the curator remains. Claim 6 (the probe's depth 1) is removed; section 12, decision 3, which the entry names, holds it.
- Comprehension: the reader could not tell why a program's imports matter. "Three each" is unclear (`Library/String.fsi:17-19`, `:29-31`: `||` with a `String`, an `EmptyString` and a `Char`). "Depth 0" is unknown.
- **wording**: "This holds for a program that imports no api; `FortressLibrary`, which imports `FlatString`'s api, reaches `FlatString`'s own `||` directly." And "String's api states `Concatenable`'s and `EmptyString`'s `||` with a `String`, an `EmptyString` and a `Char`."
- **concept**: a string's `depth`, the nesting of its `CatString` tree. Home: `library.md`.

### F-152
- **fidelity / wording**: "Their element must be a `Number` (F-151, the element bound)" labels `Number` as the bound. The bound is `T extends { Number, MultiplicativeRing[\T\] }` (`Library/FortressLibrary.fsi:1782`, `:1901`; F-151). The cold reader drew exactly this conclusion at F-229 ("`Number` would seem to meet that"). The old text said "must be a `Number`" without labelling it the bound. Write: "Their element type must be a `Number` and a `MultiplicativeRing` of itself (F-151, the element bound)."
- Otherwise pass. "extend `AdditiveGroup` and exclude `AnyMultiplicativeRing`" holds at those lines.
- Comprehension: "by design" beside R-293 left the reader unsure whether the row records a gap. R-293 is a `design limit`.
- **wording**: "(R-293, a design limit: the excluded ring)".

### F-154
- Fidelity: pass. R-254 holds the message and a catchable workaround (`requires`).
- Comprehension: pass. The reader's question (which error the `try` missed) is answered by the source: all 13 mismatches of the probe were terminal (`apl/mg/NOTES-swap.md`, "What the shared nats catch"). It does not change a decision.

### F-156
- Fidelity: pass. The limit sentence is settlement 8's (no row; the specification names none of the operations).
- Comprehension: "a limit, not a defect": **concept**, as at F-230.

### F-157
- Fidelity: pass. The measurements stay bounded to `b176a4b79`, and the rows are listed for closing.
- Comprehension: "(R-299, which says 54)" left the reader unsure which figure holds. The source: "ratio view / row scaling, n = 64: 63x (v07), 58x (Time2 against Time1); R-299 and the review say 54x" (`diag-override.md`, "Timings against R-299").
- **wording**: "(R-299, whose 54 its own timings do not give)".

### F-158
- Fidelity: pass (R-467 cut, its property kept).
- Comprehension: the reader lacked "the array diamond", its "meet" and its "leaves". The source: `Array` and `StandardImmutableArrayType` both declare `fill` and `copy`; `StandardMutableArrayType` is where they meet; the leaves are `ImmutableArray1`, `Array1`, `Array2` and `Array3` (`rung-tabulate/REPORT.md`, head and section 6).
- **concept**: the array trait diamond. Home: `library.md`.

### F-159 (merged into F-229) and F-229
- **fidelity**, a dropped condition: F-159 said that the generic factory was called "with a written static argument", "`DStore` for `mk[\RR64\](r)`, with `r: RR64`, and `BStore` for `mk[\ZZ32\](z)`". F-229 now says "Both paths then chose the `RR64` store at `RR64` and the generic store at `ZZ32`", with no written argument. Two sentences earlier, F-229 says how walk infers such a parameter, so a reader takes the probes to cover inferred arguments, which they did not. `proposals.md` names no such change. Write: "Both paths then chose the `RR64` store for `mk[\RR64\](r)` and the generic store for `mk[\ZZ32\](z)`, each with its static argument written."
- **coverage** (claim 3, the map's cut): half of claim 3, "the compiled runs used the compiler's own prelude", is a condition of claims 4 and 6, the compiled checker's results, not detail. It changes a decision on array decision A: whether the checker's acceptance of the plain-beside-generic pair was measured against the one library (it was not). Keep it: "the compiled runs used the compiler's prelude".
- Fidelity otherwise pass. Settlement 6 is checked in the code (`OverloadedFunction.validOnDeclaredDomains`, `returnRuleAtObjectArguments`, `fixedByArgument`), and the entry says "by reading". Claim 9 is removed (F-53 holds it), and R-722 is cut.
- **wording**: "`Vector[\Number,n\]` is not well-formed under the element bound of `Vector` and `Matrix` (F-151)" lost the bound's text, which the sentence's reason needs. The cold reader could not see why `Number` fails, and F-152's wording misled him. Restore "under the element bound `T extends { Number, MultiplicativeRing[\T\] }`" or say "since `Number` is no `MultiplicativeRing` of itself". `proposals.md` does not list this cut.
- **wording**: decision A is P-84's. P-85 holds the three open questions and the return. Write "(P-84, decision A; P-85, its return after the switch-over)" in place of "(P-85, the array design's open questions)".
- **concept**: a store (the object that holds an array's elements; F-159 defined it, and F-229 now uses it undefined) and the witness `typecase` with `additiveIdentity`'s cast (listed). Home: `library.md`, or a clause in the entry, since "store" serves F-229 and P-85 alone.

### F-264
- Fidelity: pass. Claim 10 removed (the map's cut) with SKEPTIC section 2.
- Comprehension: the reader noted that no test holds the `CastError` case. The source: it was observed in the review's probe `SkOddView`, and no test in the tree has such a `replica` (`rung-array-sites/SKEPTIC.md` section 3, finding 3). The entry does not state the kind.
- **wording**: "..., raises `CastError` at the ten operators; observed in the rung's review, and no test asserts it (`SKEPTIC.md` section 3, finding 3)".

### F-279
- Pass (line numbers cut, claims kept).

### F-284
- Pass. The section name "Multiplication, Division, Modulo, and Remainder Operators" is checked (`opr-overview.tex:113`).

### F-317
- Pass. It is kept against the map, and by the test that is right: no skill tells a worker to check a comment's author, and array decision A returns (P-84, P-85). The claims are verified (settlement 13).

### F-170
- Pass. The example names are checked in `rung-spec-ranges/decision-record.md` (lines 46-52), and the section "Ranges" in `ranges.tex:12`.

## The rows

- **rule**: the rows land whole, and their line citations no longer match the tree that they cite. R-729 gives the bound at `Library/FortressLibrary.fsi:1645`, `:1757` (now `:1782`, `:1901`) and the factories' `typecase` at `.fss:2597-2608`, `:2984-2995` (now `array1` at `:2854-2865`, `array2` from `:3250`). R-1079 gives `array1` at `.fss:2845-2856` (now `:2854-2865`). R-416 gives `checkSelection` at `RangeInternals.fss:125-172` (now `:129-172`). Either refresh them or pin each to the commit it was read at, as the rows' other citations are ("at c124c6b65"). Their claims, status and class are kept, and they agree with F-91, F-151 and F-229 as rewritten.

## What the text adds

Characters, old (at the base) and new; F-159's 1,735 go into F-229.

| entry | old | new | entry | old | new |
|---|---|---|---|---|---|
| F-81 | 1,100 | 817 | F-230 | 768 | 1,004 |
| F-82 | 853 | 620 | F-249 | 1,131 | 934 |
| F-83 | 1,327 | 1,463 | F-152 | 641 | 885 |
| F-84 | 1,454 | 1,216 | F-154 | 965 | 954 |
| F-89 | 592 | 650 | F-156 | 569 | 660 |
| F-90 | 1,753 | 1,211 | F-157 | 1,111 | 1,125 |
| F-91 | 602 | 673 | F-158 | 630 | 622 |
| F-92 | 581 | 1,137 | F-159 | 1,735 | merged |
| F-93 | 518 | 848 | F-229 | 1,553 | 2,575 |
| F-276 | 1,428 | 802 | F-264 | 2,099 | 1,849 |
| F-278 | 1,557 | 1,425 | F-279 | 913 | 871 |
| F-119 | 830 | 931 | F-284 | 456 | 489 |
| F-133 | 1,229 | 1,844 | F-317 | 763 | 705 |
| | | | F-170 | 687 | 686 |

Total 27,845 to 26,996.

Sentences added, each with its reason; each passes the test unless said:
- F-83: `left` and `right` (claim in from F-90); the test's `left`/`right` clause and the two detail pointers (the claims' evidence).
- F-84: "By the foundations review's ruling" (marks the ruling's source, settlement 1); the Types chapter and POPL sentence (evidence, moved); the judgement's pointer (evidence).
- F-89: the corrected evidence and "no test asserts `#(0,n,m)`" (a limit: what is not tested).
- F-91: the file, R-416's and P-52's words (pointer words).
- F-92: F-421's claim, section, source, test and report (claim in).
- F-93: the worker's choice (settlement 3); the two tests (evidence that a worker who changes the predicate or the pairs runs); `RelationalPredicateCondition` (the search name).
- F-119: `I`'s bound and "read in the api" (evidence and a condition).
- F-133: the mapped reverse and `SUFFIX_SUM` with their tests and reports (claims in); P-77's words.
- F-152: the api's `extends`/`excludes` and "read in the api" (evidence); the vocabulary report (evidence's source).
- F-156: the limit sentence (settlement 8; it stops a row being filed).
- F-157: "In the library" (scope).
- F-170: the examples' names and "Read in ranges.tex" (search names; evidence kind).
- F-229: F-159's claims (the merge); "by reading, it still refuses it" (settlement 6).
- F-230: the team's comments sentence (settlement 4; it stops a row being filed); the evidence's correction.
- F-284: the section's name (in place of line numbers).

None fails the test, but F-133's widened opening, which adds a false claim (above).
