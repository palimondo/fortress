<!-- The sources check of the specified-types inventory's question Q-B and climb batch 42's fork X26, whether the specification's 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` coerce implicitly into `RR32` and `RR64`: every way that the team's sources and the curator's decisions allow, what each way does to overload resolution beside the existing number types, which ways the sources settle and which they leave open, written 2026-12-19 by an Opus worker from `main` at `48fe22bd58`, reading the sources and running four probes with a program's own types on both paths, no file of the original tree changed. -->

# Do the 8- and 16-bit integer types coerce into the floats?

The question is the inventory's Q-B (`reviews/specified-types-inventory-2026-12-17.md`, section 5) and fork X26 of `coordinator/CLIMB-BATCH-42.md:849`, owed before rung I declares the four types (P-196). Citations are of `main` at `48fe22bd58`. A run is cited as probe P1 to P4 and listed under "Receipts". Where a claim is read and not run, it says so.

## The answer

- **The team's sources do not settle it.** None of them makes a value of an integer type coerce into `RR32`. The Working Draft's one sentence on the point says that integer values convert to floating-point values, with no type named and no exactness condition (`Specification-1.0-frozen/basic/conversions-coercions.tex:64-66`). The team's later code goes the other way: the compiler's prelude declares no coercion from any integer type into either float (`a874948ac:ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:412-414`, `:443-445`). The interpreter's library put every integer type below `RR64` and none below `RR32` (`a874948ac:Library/FortressLibrary.fsi:335`, `:406`; `a874948ac:ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:47`). The 2012 restart and the papers say nothing on the point.
- **The curator's decisions settle it by their letter, but two of P-74's own sentences then conflict for four pairs of types.** P-74 says that an exact conversion is implicit, and P-75 gives his words: "if it fits, then there should be direct conversion. No question about it." Every 8- and 16-bit value fits in `RR32`, which has a 24-bit significand, and in `RR64`. So by that letter each of the four types coerces into both floats. That is X26's default and the inventory's option (a). It then makes a `ZZ8` or `ZZ16` with an `NN16` reach both `ZZ32` and `RR32`. Neither of those types coerces into the other, so:
  - each operator that both `ZZ32` and `RR32` declare is a static error for such a pair ("Ambiguous coercion", on both paths: probe P1);
  - a generic function over such a pair takes its type parameter's bound and leaves the arguments unconverted (probe P2).

  Both results go against P-74's other sentence, that a generic call over mixed widths takes the narrowest type into which its arguments coerce, which would be `ZZ32` here. This is the conflict that R-575 holds for `NN32` into `RR64`, which is not built. It is unanswered as review-queue item 21 (which way to build it) and item 281 (whether to withdraw P-75, default withdraw).
- **Left open for the curator:** which of P-74's two sentences gives way for these four pairs. It is the question of items 21 and 281, asked for one more edge, `NN16` into `RR32`. One answer settles all three. Section 4 lists what each answer builds.

## 1. The rule that decides each case

The specification resolves a call that no declaration fits without coercion as follows (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution", `:560-576`, `:627-636`). Among the declarations that coercion makes applicable, it chooses the one that is more specific than every other. A type `T` is no less specific than a type `U` when `T` is a subtype of `U`, or when `T` excludes `U`, coerces into `U`, and rejects `U`. `T` rejects `U` when every type that `T` coerces from excludes `U`. A type parameter is the whole type of its parameters, as in `pick[\T\](a: T, b: T)`. Such a parameter takes the narrowest such type that every argument converts into. Where there is none, it takes its bound, and no argument is converted (`Specification/basic/inference.tex:81-98`). "The rule settles only a tie that a numeral makes. Where an argument that is not a numeral leaves the declarations applicable to a call only with coercion tied, no declaration is the most specific, and the call is a static error" (`:421-424`).

So the floats enter a mixed call only where both arguments coerce into a float that does not hold their integer join exactly. `ZZ32` into `RR32` can lose precision, so `ZZ32` does not coerce into `RR32`, and the two tie wherever both are reachable. `ZZ16` does coerce into `RR32` under P-74's letter, and it rejects `RR32`, so `ZZ16` wins over `RR32` (probe P4).

The ties fall at exactly four ordered pairs of the new types: `ZZ8` with `NN16`, `ZZ16` with `NN16`, and the same two pairs in the other order. Their narrowest integer type is `ZZ32`, which holds no 16-bit unsigned value as a narrower type would. Every other pair of the new types has a 16-bit join that wins: `ZZ8` with `NN8`, `ZZ8` with `ZZ16` and `ZZ16` with `NN8` give `ZZ16`, and `NN8` with `NN16` gives `NN16`. I counted the pairs from the rule; probes P1 and P4 run one of each kind with a program's own types.

## 2. What each source says

In the brief's order of weight. "The late positions" are those of `fortress-repo`'s exploring part: the exclusion rule, specialisation, the flattened compiled number tower, the 2012 Return Type Rule write-up and the POPL 2019 paper.

- **The specification (`Specification/`, the revival's revision).** It names the four types among its integers and says that the numeric types are mutually exclusive (`basic/types-vals-vars.tex:590`, `:600-604`), but it gives the four types no coercion and no operation. Its coercion sentences are the revival's text of P-74 for the existing types:
  - "Fortress supports the automatic conversion of values of type ℤ32, and of integer numerals, to the floating-point type ℝ64; a value of any other integer type is converted to ℝ64 explicitly" (`basic/conversions-coercions.tex:64-68`).
  - Its box reads P-74 as naming edges, not as a general rule: "The conversion from ℕ32, though exact, stays explicit, since that decision names only ℤ32 and the numerals" (`:81-82`).
  - "ℝ32 (RR32) coerces from both numeral types", and "Every other conversion between number types is written explicitly" (`basic-lib/numbers.tex:45`, `:58`).
  - Example 1 lets a decimal integer literal stand for any floating-point parameter. Example 2 lets a float of a shorter format stand for a longer one. Neither example speaks of an integer value (`basic/conversions-coercions.tex:212-216`).
  - The Meet Rule's clause on coercions asks, for two overloads that neither exclude each other nor rank as more and less specific, for a declaration at each pair of the types they coerce from that do not exclude each other. The paragraph keeps two drafts of the rule one after the other (`advanced/overloading.tex:286-303` for functions, `:486-505` for functional methods).
  - `widens`, the specification's answer to a narrow computation stored wide, is a widening coercion, and it settles no tie (`basic/conversions-coercions.tex`, "Automatic Widening"). P-74 defers it.
- **The Working Draft (`Specification-1.0-frozen/`, the February 2011 text imported on 2009-11-06 by `0f49d86983`).** "Fortress supports the automatic conversion of integer values to floating-point values" (`basic/conversions-coercions.tex:64-66`). The four types are named at `basic/types-vals-vars.tex:513-515`, and no coercion of theirs is given anywhere. Read literally, the sentence makes every integer type coerce into every float, lossy conversions included. That reading is way W5 below.
- **The 2012 restart (`Documentation/Specification/`, Luchangco, `275b907733`, 2012-05-31).** It names the four types (`Prose/Language/types.tick:988-992`). It defines the coercion relation without saying which number types coerce (`:393-400`, `:938-947`). Its coercion chapter is a heading only (`Prose/Language/coercion.tick:12`), and its library chapter declares no coercion. So the restart is silent on the point.
- **The papers (`Papers/`).** They are silent. The only mentions of coercion are an arrow type's (`Variance/resolve.tex:1073-1075`) and a remark on casts (`Implementation/TypeMapping.tex:230`). The POPL 2019 paper, a late position, models no coercion (`research/extracts/ParkPOPL2019-extract.md:129-131`; `coordinator/map/design-intent-sources.md:102`).
- **The team's libraries, at the team's last commit `a874948ac`.**
  - The interpreter's library was a nested tower. Every integer type lay below `QQ`, which lay below `RR64` (`Library/FortressLibrary.fsi:335`, `:370`, `:406`, `:461`), and `RR32` was a leaf below `RR64` (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:47`). So an integer value was an `RR64` and never an `RR32`, by subtyping, also where the conversion lost precision. P-43 replaced this tower.
  - The compiler's prelude is the flattened tower, a late position. `RR64` coerces from `FloatLiteral` and `RR32` only, and `RR32` from `FloatLiteral` only (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:412-414`, `:443-445`). `ZZ32` and `NN32` convert by the written `asRR64` (`:253`, `:310`), and `IntLiteral` too (`:375`). No integer type coerces into either float.
- **The one library today.** `RR32` coerces from the two numeral types only (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:43-44`). `RR64` coerces from `ZZ32`, `RR32` and the numeral types (`Library/FortressLibrary.fsi:296-299`). `NN32` does not coerce into `RR64` (R-575).
- **The curator's decisions.**
  - P-74 holds two sentences. One says that each wider integer type coerces from each narrower one, and that an exact conversion is implicit and a lossy one written out. The other says that a generic call over mixed widths infers the narrowest type into which its arguments coerce. It names `ZZ32` and the numerals into `RR64`. Its history gives the general sentence as the form of his answer 8 of 2026-09-26, "Option 1, agreed." (`POSITIONS-history.md:1702-1706`).
  - P-75 is the general rule in his own words, 2026-09-29: "if it fits, then there should be direct conversion. No question about it." (`POSITIONS-history.md:810`, `:1708`). It is not built (R-575, `CONTESTED`). Its entry says that each way to build it changes a decided behaviour, so the choice of a way is not a worker's.
  - P-196 builds the four types now. It says nothing of their coercions.
  - P-46 says that a value's conversion never changes which declaration runs when one already fits. P-165 says that a number type declares `=` at each type that it coerces into. P-66 corrects the JVM's defaults where they lose precision. P-26 makes the team's later decision win where the team made it the language's rule. P-8 lets the curator decide by the goal where the sources give no answer.
  - Review-queue item 21 holds three ways to build P-75: about 32 mixed-width declarations; the conversion alone; or `ZZ64` into `RR64` as well. Item 281 asks whether P-75 should be withdrawn, with a default of withdraw, on the ground that "the compiler's prelude declares no coercion from an integer type to a float type, and the specification's general sentence is early text" (`coordinator/review-queue.md:221-240`).

## 3. The ways, and what each does to overload resolution

Seven ways are open. "Edge" means a declared coercion. The effects below are for programs that use the new types. No program can name the four types today (R-1526), so only W5 and W6 change the behaviour of an existing program.

| Way | The float edges of `ZZ8`, `ZZ16`, `NN8`, `NN16` | Whose shape it is |
|---|---|---|
| W1 | All eight: each type into `RR32` and `RR64` | P-74's exactness sentence and P-75's words; X26's default; the inventory's (a) |
| W2 | W1, plus a declaration at each of the four tied pairs for every operator that `ZZ32` and `RR32` both declare | The Meet Rule's remedy (`advanced/overloading.tex:286-303`); item 21's first way, for these types |
| W3 | Into `RR64` only; into `RR32` written out | The team's interpreter library (no integer type below `RR32`); the inventory's (c) |
| W4 | None; both written out | The team's compiler prelude, the late position; item 281's ground |
| W5 | W1, plus `ZZ32` into `RR32`, which can lose precision, so that `ZZ32` wins the tie. Or the Working Draft's literal sentence, every integer type into every float | The Working Draft's sentence; item 21's third way, for these types |
| W6 | W1, plus a new rule that, of two otherwise tied candidates, prefers the integer type to the float | No source; the inventory's (b) |
| W7 | Seven: every edge but `NN16` into `RR32`, which is written out. A variant writes out the signed types' `RR32` edges instead | The tree's present treatment of the same edge one width up: `NN32` into `RR64` is exact and written out, pending P-75 (R-575) |

What each does, beside the existing number types:

1. **A mixed pair of new types at an operator that both `ZZ32` and `RR32` declare.** The pairs are `ZZ8` or `ZZ16` with `NN16`. I read sixteen such operators in the two apis: `+`, `-`, `/`, `<`, `<=`, `>`, `>=`, `CMP`, `DOT`, `TIMES`, juxtaposition, `MIN`, `MAX`, `MINMAX`, `MINNUM` and `MAXNUM` (`Library/FortressLibrary.fsi:589-663`; `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:41-121`; read, not run). `=` is not among them: `opr =(a: Any, b: Any)` fits without coercion (`Library/FortressLibrary.fsi:69`; P-46).
   - W1: the call is a static error on both paths (probe P1). The library loads, since neither path checks the Meet Rule's coercion clause at the declarations: R-391 holds the compiled path, and the draft row of section 6 holds walk.
   - W2: `ZZ32`, by the mixed declaration: 4 pairs × 16 operators, 64 declarations in the api and the body.
   - W3, W4, W5, W6, W7: `ZZ32`, as P-74's promotion asks (probe P3).
2. **A generic function over such a pair, as `pick[\T\](a: T, b: T)`.**
   - W1 and W2: `T` takes its bound, and the arguments stay unconverted (probe P2). W2's declarations do not reach a type parameter.
   - The other five ways: `ZZ32` (probe P3).
3. **One new value at a function or operator that both floats declare and the new type does not, as `SQRT`** (`FortressBuiltin.fsi:88`; `FortressLibrary.fsi:346`).
   - W1, W2, W5 and W6: `RR32`'s declaration runs, because `RR32` coerces into `RR64` and rejects it (probe P2, `s(F32)`). So `SQRT` of a `ZZ16` would answer an `RR32` where `SQRT` of a `ZZ32` answers an `RR64`.
   - W3: `RR64`'s declaration runs (probe P3, `s(F64)`).
   - W7: as W1 for `ZZ8`, `ZZ16` and `NN8`, and as W3 for `NN16`.
   - W4: no declaration applies until the program writes `x.asRR64`.

   The `SQRT` example is read from the rule, not run. The specification's remedy for a narrow computation stored wide is `widens`, which P-74 defers.
4. **A new value with a float value.**
   - `z16 * r32`: `RR32` under W1, W2, W5, W6 and W7. It is `RR64` under W3, and under W7 for an `NN16`. It is a static error under W4.
   - `z16 * r64`: `RR64` under every way but W4.
5. **A new value with an `NN32`, once P-75 is built.** For a signed new type, at an operator that both `ZZ64` and `RR64` declare, the call ties, as R-575 says for `ZZ32` with `NN32`. That holds under every way that gives the signed types an `RR64` edge: W1, W2, W3, W5 and W7. W4 has no tie, and W6 gives `ZZ64`. So the answer to item 21 reaches the new types under W1, W2, W3, W5 and W7.
6. **`=`, under P-165.** A new type declares `=` at each float that it coerces into: both under W1, W2, W5 and W6; `RR64` under W3; neither under W4; under W7, both for `ZZ8`, `ZZ16` and `NN8`, and `RR64` only for `NN16`. Elsewhere `z16 = r32` is `SEQV`, which answers `false` with no error, as `ZZ64` with `RR64` does now.
7. **Numerals.** A numeral converts where it stands (P-173), and no way changes that, except W2's numeral cost. A numeral beside a mixed declaration, as `z16 + 1` beside `+(ZZ16, NN16)`, reaches both `ZZ16`'s `+` and the mixed one by its own coercions. The numeral rule then reads the tie as the default `ZZ32` (`Specification/basic/inference.tex:389-400`), and `ZZ32`'s `+` runs. So `x: ZZ16 := x + 1` is refused. The same cost was measured for `NN32`: with R-575's first way, the checker typed `u + 1` at `ZZ64` (`compile-ladder/rung-numeral-library/SKEPTIC.md:238-240`). For the new types this is read from the rule, not run.
8. **What only W5 and W6 change in today's tree.**
   - W5's `ZZ32` into `RR32` sends every `ZZ32` with an `RR32` to `RR32`'s operators, at one rounding. Today that pair goes to `RR64`.
   - W6 changes the rule at `Specification/basic/inference.tex:421-424` and the order of `basic/conversions-coercions.tex:568-576` for every type. It also settles R-575 once P-75 is built.

## 4. What the sources settle, and what they leave open

**Settled:**

- **Into the wider integer types, `ZZ` and `QQ`: implicit.** P-74's first sentence covers these edges, and the specification's pattern of `QQ` from each integer type covers `QQ` (`basic-lib/numbers.tex:41`). This is not in question.
- **No lossy conversion is implicit.** `ZZ32` stays out of `RR32` (P-74, P-66), and so W5 is out.
- **Each way's effect on resolution.** The specification's resolution and inference rules (section 1) fix what each way does, and both paths follow them: probes P1 to P4 ran on walk and, compiled under the one library, on the compiled path.
- **The letter of POSITIONS gives W1.** P-74's exactness sentence and P-75's words cover all eight float edges.

**Left open:**

- **Whether the exactness sentence reaches float targets beyond the edge that P-74 names.** No source of the team answers this. The Working Draft's general sentence says yes but is early text. The compiler's prelude says no to every float, and the interpreter's library says no to `RR32`. The revised specification reads P-74 as naming its edges (`basic/conversions-coercions.tex:81-82`). Item 281 asks to withdraw P-75 on that ground. Where the sources give no answer, P-8 gives the choice to the curator.
- **If the edges into `RR32` stand, how the four-pair tie is met.** The curator can accept it (W1), add mixed declarations (W2) or add a rule (W6). W7 removes it by leaving `NN16` into `RR32` written out, as the tree leaves `NN32` into `RR64` today.
- **Which way keeps P-74 whole.** Under W1 and W2, P-74's promotion fails for the four pairs at generic functions, and under W1 at the operators too. Under W3, W4 and W7, P-74's exactness sentence fails for the float edges that each way writes out. W6 keeps both sentences, by a rule that no source has.

## 5. Options that a POSITIONS entry rules out

- **W5 is ruled out** by P-74, "a conversion that can lose precision is written out", and by P-66.
- **W3, W4 and W7 are ruled out by P-74's exactness sentence and by P-75's words while P-75 stands.** W3 writes out four exact edges, W4 eight, and W7 one. If item 281 withdraws P-75, the specification's reading of P-74 as naming its edges is what remains. W4 then follows the compiler's prelude, and W3 and W7 follow P-74's one named float edge by analogy.
- **No entry rules out W1, W2 or W6 by name.**
  - W1 builds, for four new pairs, the same conflict between P-74's two sentences that P-75's entry keeps waiting for the curator: "Each way to build it changes a decided behaviour, so the choice of a way is not a worker's". So X26's default is not a choice that the letter of POSITIONS settles.
  - W2 leaves P-74's promotion unmet at generic functions.
  - W6 changes the specification's resolution and inference rules, which P-46, P-48, P-49 and P-74 are stated in. No source of the team has the rule. P-198 asks that dispatch be designed against what the team's sources specify, and they specify the relation at `basic/conversions-coercions.tex:568-576`.

## 6. For the record

**Defects.** One, measured: walk loads two overloads that one argument pair reaches only by coercion, neither more specific, which the Meet Rule refuses. Walk refuses only the call (probe P1). R-391 holds the compiled half. The draft row passes `python3 explorations/coordinator/tools/ledger.py check --rows FILE` ("1 rows, 0 fail the template", with a number in place of `?`):

    | ? | walk loads two overloads that one argument pair reaches only by coercion, neither more specific, though the Meet Rule refuses them: `g(a: I32, b: I32)` beside `g(a: F32, b: F32)`, both types coercing from `W16` and `U16`; walk refuses only the call | NEGATIVE-VERIFIED | implementation gap (walk) | `advanced/overloading.tex`, "Meet Rule" | none | small-types float coercions review | siblings: 391, the compiled half. Probe `SubFloatTieA.fss`, not kept: value objects `W16`, `U16`, and `I32`, `F32`, `F64` each with `coerce(x: W16)` and `coerce(x: U16)`, the three `g`, and `g(W16(1), U16(2))` in `run()`, at `48fe22bd58`: walk prints `reached`, then 'Ambiguous coercion, args = (W16,U16), applicable with coercion = {coerced g(a:I32,b:I32) ... coerced g(a:F32,b:F32) ... coerced g(a:F64,b:F64) ...}', exit 1. Implicit coercions of `ZZ16` and `NN16` into both `ZZ32` and `RR32` would give every operator that the two declare this shape. |

**Corrections to the inventory's Q-B and to fork X26.**

- The inventory says that "a generic call over them is 'Ambiguous coercion' (P-74's promotion)". It is not: the type parameter takes its bound, and the arguments stay unconverted (`Specification/basic/inference.tex:93-98`; F-141, F-173; probe P2). Only an overloaded operator or function is a static error (probe P1).
- The inventory's option (a) says that "the ambiguity stands, as for `NN32` today". Today `NN32` does not coerce into `RR64`, and nothing is ambiguous. The ambiguity is what building P-75 would cause (R-575, F-131).
- The tie is not general across the new types. It falls at four ordered pairs only, those with `NN16` and a signed type (section 1).
- X26 calls W1 "P-74's letter". It is the letter of P-74's exactness sentence and against the letter of its promotion sentence, for those four pairs.

**Sentences of the specification made false.** None: nothing was changed. These are the sentences that each way would need to revise when rung I adds the types:
- "a value of any other integer type is converted to ℝ64 explicitly" (`Specification/basic/conversions-coercions.tex:67-68`), under every way but W4;
- "ℝ32 (RR32) coerces from both numeral types." (`basic-lib/numbers.tex:45`), under W1, W2, W5, W6 and W7;
- "Every other conversion between number types is written explicitly" (`:58`), which needs the new edges added under every way but W4;
- "Where an argument that is not a numeral leaves the declarations applicable to a call only with coercion tied, no declaration is the most specific, and the call is a static error." (`basic/inference.tex:422-424`), under W6.

**Decisions.** None taken. The choice is the curator's: it changes either P-74's promotion for four pairs or its exactness sentence for one to eight edges, and P-75 says that such a choice is not a worker's.

**For FACTS.**
- **No source of the team makes a value of an integer type coerce into `RR32`.**
  - **Evidence**, read in the code and the texts, no run:
    - The compiler's prelude at `a874948ac` declares no coercion from any integer type into `RR32` or `RR64`: `RR64` coerces from `FloatLiteral` and `RR32`, and `RR32` from `FloatLiteral` (`CompilerBuiltin.fsi:412-414`, `:443-445`).
    - The team's interpreter library at `a874948ac` places every integer type below `RR64` and none below `RR32` (`Library/FortressLibrary.fsi:335`, `:406`; `FortressBuiltin.fsi:47`).
    - The restart and the papers state no numeric coercion. The Working Draft's general sentence names no float type (`Specification-1.0-frozen/basic/conversions-coercions.tex:64-66`).
  - **Limits:** the one library and the revised specification are the revival's and are not counted.
  - **The choice it informs:** a worker who cites "the team's sources" for the sub-word types' `RR32` edges cites the curator's P-74 and P-75, not the team.
  - **Defects:** none.
  - **Detail:** section 2.

**Commands.** A compiled run under the one library in a private caches folder needs the one library's jars there. I copied them as `cp -a default_repository/caches-one <scratch>/caches-one`, then ran `FORTRESS_LIBRARY=one FORTRESS_CACHES=<scratch>/caches-one bin/fortress compile P.fss` and `... bin/fortress run P` from the program's folder. The copy is 70 MB, and its entries name this tree's paths, so it serves only this tree. `/usr/bin/time` is not installed in the container.

**Rules for the skills.** A question about the library's coercions can be probed without editing the library. A program's own value objects with `coerce` declarations, one standing for each number type, reproduce the specification's resolution on both paths. Probes P1 to P4 did so and agreed with the rule on every call.

**Questions for the curator.** One decision not taken:

- **The question.** Do `ZZ8`, `ZZ16`, `NN8` and `NN16` coerce implicitly into `RR32` and `RR64`? It is the inventory's Q-B and fork X26, and the same question as review-queue items 21 and 281 asked for one more edge.
- **The sources and their dates:**
  - The Working Draft's general sentence, imported 2009-11-06.
  - The team's interpreter library, to 2012: a nested tower in which no integer is an `RR32`.
  - The team's compiler prelude, 2009 to 2012, a late position: no integer type coerces into a float.
  - The restart of 2012-05-31: silent.
  - The papers, the POPL 2019 paper among them: silent.
  - P-74 of 2026-09-26 and P-75 of 2026-09-29, whose letter gives all eight edges. P-75 is unbuilt and contested (R-575; items 21 and 281).
- **The ways and what each changes:** section 3.
  - W1 builds the eight edges. The four pairs then fail at 16 operators and take the bound at generic functions.
  - W2 adds 64 mixed declarations, with the numeral cost of item 7 in section 3.
  - W3, W4 and W7 write out four, eight or one of the edges.
  - W6 adds a resolution rule.
  - W5 is ruled out.
- **Which keeps the current behaviour.** Every way but W5 and W6 keeps every existing program's behaviour, since no program can name the types (R-1526). W7 treats `NN16` into `RR32` as the tree treats `NN32` into `RR64` today, and an answer to items 21 and 281 would move both edges the same way.

## Receipts

**The probes.** Each one stands a program's own value objects in for the number types: `W16` and `U16` for `ZZ16` and `NN16`, `I32` for `ZZ32`, `F32` for `RR32` and `F64` for `RR64`. P4 adds `W8` and `U8`.
- **Setup.** The skill's setup lines from `/home/user/fortress` at `48fe22bd58`, then, in a scratch folder `$S/p`:
  - for walk, `FORTRESS_CACHES=$S/caches bin/fortress walk P.fss`;
  - for the compiled path, `FORTRESS_LIBRARY=one FORTRESS_CACHES=$S/caches-one bin/fortress compile P.fss` and `... run P`, with `$S/caches-one` a copy of `default_repository/caches-one`.
- **What the programs share.** Every value object is `value object X(v: ZZ32)`, and a coercion is written `coerce(x: W16) = F32(x.v)`. The other declarations are:

      g(a: I32, b: I32): String = "g(I32, I32)"      (* and the same at F32 and at F64 *)
      s(x: F32): String = "s(F32)"                    (* and at F64 *)
      pick[\T\](a: T, b: T): T = a
      kind(r: Any): String = typecase r of I32 => "I32"  F32 => "F32"  W16 => "W16, unconverted"  else => "other" end

**P1, `SubFloatTieA.fss`, the tie under W1.** `I32`, `F32` and `F64` each coerce from `W16` and `U16`, and `F64` also from `I32` and `F32`. `run()` prints `g(W16(1), U16(2))`.
- Walk, exit 1:

      reached
      com.sun.fortress.exceptions.ProgramError: .../SubFloatTieA.fss:29:13-28:
      Ambiguous coercion, args = (W16,U16), applicable with coercion = {coerced g(a:I32,b:I32):FortressLibrary.String (I32,I32)->String ...,coerced g(a:F32,b:F32):FortressLibrary.String (F32,F32)->String ...,coerced g(a:F64,b:F64):FortressLibrary.String (F64,F64)->String ...}

- One-library compile, exit 255:

      .../SubFloatTieA.fss:29:13-28:
          Ambiguous coercion in call to function g: of the declarations applicable to an argument of type (W16, U16) only by coercion, none is more specific than every other: (I32, I32)->String; (F32, F32)->String.
      File SubFloatTieA.fss has 1 error.

**P2, `SubFloatNoTieA.fss`, W1's other calls.** The same types, with `s` and `pick`. `run()` prints `s(W16(1))` and `kind(pick(W16(1), U16(2)))`. Walk exit 0, and the one-library compile and run exit 0, each printing:

    reached
    s(F32)
    W16, unconverted

**P3, `SubFloatC.fss`, the shape of W3.** As P2, but `F32` declares no coercion, and `run()` also prints `g(W16(1), U16(2))`. Walk exit 0, and the one-library compile and run exit 0, each printing:

    reached
    g(I32, I32)
    s(F64)
    I32

**P4, `SubFloatChainA.fss`, a pair with a 16-bit join under W1.** `W8` and `U8`, with `W16` coercing from both. `I32` and `F32` each coerce from `W8`, `U8` and `W16`, and `F64` from all five. `g` is declared at `W16`, `I32`, `F32` and `F64`, and `run()` prints `g(W8(1), U8(2))` and `kind(pick(W8(1), U8(2)))`, with a `W16` arm in `kind`. Walk exit 0, and the one-library compile and run exit 0, each printing:

    reached
    g(W16, W16)
    W16

**The operators that both `ZZ32` and `RR32` declare at their own type** were listed with `grep -o "opr [^ (]*\s*(self, *[a-z]*: *ZZ32)"` over `Library/FortressLibrary.fsi:589-663`, and with the same `grep` at `RR32` over `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:41-121`. Comparing the two lists gave 17 names, `=` among them. Juxtaposition was added by hand, since `RR32` declares it across two lines (`FortressBuiltin.fsi:85-86`).
