<!-- The ground of review-queue items 710 and 711 and of P-208's removal, written on 2026-12-22 by an Opus worker from the record at `8fd26da9a8`: why the revival closed `AnyIntegral` (the library's operators between an array and a number, in `02d09a39f5`) and whether that reason still holds; that the specification defines `ZZ128`, and what blocks it; what other decisions already said of P-208's sentences; and by which decision each of the 47 places of `reviews/library-special-cases-2026-12-22.md` stands or ends. It corrects that review twice: `AnyIntegral` closed on 2026-09-19, not 09-27, and the `where` clause in the comment is the revival's text, not the team's. P-208 was removed and item 710's default changed after it (`57b52af253`); it says nothing of what landed since. -->

# Why `AnyIntegral` is closed, what the specification says of `ZZ128`, and what P-208 repeated

Condensed from the record on 2026-12-22, from `main` at 8fd26da9a8. Nothing was built or run. Paths are under `explorations/` unless they start with `Library/`, `ProjectFortress/`, `Specification` or `Documentation/`. "Special-cases review" is `reviews/library-special-cases-2026-12-22.md`. "Inferred" marks a conclusion of mine that no report states. The curator's words on the closure, on `Number` and on the representation are named by their times in the histories of P-44, P-160 and P-192.

P-208 as it stood that day (`coordinator/POSITIONS.md:41` at 8fd26da9a8), by sentence:

- S1. "Fortress is a small core, and the standard library is built on it by the same means that a user's program has."
- S2. "Whatever the library defines for its types, a program can define for its own: a user's `ZZ128` plugs in the way the library's `ZZ64` does."
- S3. "Some things in the compiler are necessary to land Fortress on the JVM, and they stay."
- S4. "The flexible core, in the checker, the code generator and the rest, holds no special cases or hacks for the library's types."
- S5. "Why: that is the whole premise of a small language."

It was written three times in twenty minutes (12:06, 12:14 and 12:24 UTC; `coordinator/POSITIONS-history.md:5486-5500`): an absolute form, a softened one, and the present one. None is signed.

## 1. The shape of the number types

### Why flat

- The exclusion rule: no type may be two instantiations of one generic. In the nested tower a `ZZ32` was an `Equality` at five types. 61 of the checker's 103 errors on the library were this (`reviews/exclusion-design-brief.md`, section 1).
- The team kept the rule, in its papers of 2011 and 2012 and at POPL 2019, and flattened the compiler's prelude in 2009 and 2010 (P-43 and its history).
- The specification says that the number types "are mutually exclusive" (cited in P-43's history, block of 2026-10-29).
- The price known then: `Number` loses its arithmetic, so `SUM`, the vectors and every generic body need an algebra bound instead (`reviews/mie-probes/flat-world-for-users.md`, section 5; P-78; F-151).

### Why `AnyIntegral` was closed: the arrays' operators with a number

- The revival closed it on 2026-09-19, commit `02d09a39f5`, not on 2026-09-27 as the special-cases review says (place 31). On 09-27 the list grew to five types (`d846e3644`); on 2026-12-20 to nine (`e143d45f00`).
- The reason is in the commit message and in `reviews/library-scalar-extension-review.md`, changes 1 and 3. The library's `+`, `-`, `MIN`, `MAX` between an array and one number became generic over `T extends Number`. `Vector` and `Matrix` are arrays and additive groups at once, so walk could accept these operators beside `AdditiveGroup`'s `+` and the orders' `MAX` only if it could prove that a `Number` is no such group. It proved that by reading the `comprises` clauses from `Number` down to objects. `AnyIntegral` was the one open link.
- With the link open again, walk refused the whole library at load (`reviews/anyintegral-comprises-ways.md`, way 1; `compile-ladder/rung-exclusion-remainder/REPORT.md:52`).
- microGPT's softmax, `z - (BIG MAX z)`, is such an operator (`reviews/number-closure-2026-11-05.md`, section 5; P-88).
- The review of 2026-09-20 named the price: the closure "seals the integral layer against users", the one place where a user could hang an integer type of their own (`library-scalar-extension-review.md`, change 3, "Two further costs").

### Why P-44 keeps it closed

- P-44's own reason is another one: by the team's 2012 texts a clause says where a trait's values come from, and the list is true of every value the library makes (`reviews/anyintegral-comprises-judgement.md`, sections 1 and 3).
- P-44 does not state the operators' reason. Neither does P-60.
- P-44 calls a program's own `Integral` that the checker accepts "a hole", and leaves it open (R-487).

### Why `Number` was opened

- A vector or matrix of a program's own complex numbers. `Vector` and `Matrix` bound their element by `Number` and `MultiplicativeRing[\T\]` (P-160; F-151).
- The prelude, the specification and the team's test `extendNumber.fss` leave `Number` open (P-160).
- It could go only after walk learned to read the operators' pairs as the checker does (P-152, P-157; R-804, fixed in `c41c3d2b0`; F-318). Before that, 603 of 741 walk tests failed without the clause (`number-closure-2026-11-05.md`, section 2, point 6).

### Does the operators' reason still hold for `AnyIntegral`?

- Inferred: no. The proof started at `Number`'s clause, which is gone, and the library loads (`compile-ladder/rung-walk-vector-scalar/REPORT.md`, section 4; P-160). So these operators no longer rest on `AnyIntegral`'s list.
- No run since then has opened `AnyIntegral`. P-44's history (block of 2026-12-11) says so. Review-queue item 284 calls the measurement due, "a worker's probe".

### What breaks if it opens

Measured on 2026-10-24, with the clause `comprises Integral[\I\] where [\I extends Integral[\I\]\]` (`perf-probes/anyintegral-comprises-where/REPORT.md`):

- Both front ends refuse the clause, since `AnyIntegral` declares a coercion (R-831). A 12-line probe fix passes it.
- The checker then finds 0 errors, but ran out of memory at 4 GB and passed at 11 GB.
- Walk refused the library in every variant: 556 of 683 tests, on the arrays' `+`. That was before R-804's fix.
- An object that covers `AnyIntegral` by one body for each listed type is refused, rightly.
- It estimated three prerequisite rungs and a library rung.

Argued only:

- With no clause at all: `Number`'s way. For `AnyIntegral` it was last tried in September, and walk refused it.
- The library's lists over the integer types need an `else` (special-cases review, section 5).
- The random generator of the library's test tool picks an integer type from the clause (`compile-ladder/rung-library-small-integer-types/REPORT.md`, sections 1 and 2). When `Number` lost its clause this generator recursed until the stack overflowed (`number-closure-2026-11-05.md`, section 2, point 7).

### What a program's integer cannot do because it is closed

By F-597 and section 3 of the special-cases review:

- Name `AnyIntegral` in its header. `Integral[\ZZ128\]` alone passes.
- Serve as a shift count or an exponent: `MatchFailure`, since the library reads those by a list of the nine types with no `else` (R-1625). The cure, an `else`, does not need the clause opened (item 710, "Needed by").
- Rest on a sound check. The checker lets nine bodies cover `AnyIntegral`, so a program's integer can reach a method with no body for it (R-487; the probe above, section 2). P-60's proof assumes that this cannot happen.
- Nothing else. `SUM`, the vector operators and computed constants fail for other reasons (point 5).

### Did the review and items 710 and 711 weigh these reasons?

Item 710 and the review's question 1: in part.

- Weighed: P-44, the hole, the lost cover by nine bodies, R-831, the checker's memory.
- Not mentioned: the operators between arrays and numbers, for which the clause was written; walk's refusal of the library in the very probe that they cite; that walk's fix has probably removed that obstacle; the September reports.
- Wrong: both call `comprises Integral[\I\] where [\I\]` "the clause that the team left in a comment". The team never wrote it. The revival did, on 2026-09-23 (`c2b4e2c959`), in the form of the team's comments on other traits (`reviews/walk-leaning-decisions.md:32`; checked in git: the team's last tree has `trait AnyIntegral extends { QQ } end` and no comment). P-44's words, "a comment in the team's `NOT YET` form", are correct. The judgement of 2026-09-28 has the same mistake.
- One-sided: "the library was more open too" is true of `AnyIntegral`, `SUM`, `array1` and the ranges. But the team's `Number` was closed, `comprises { RR64 }` (`number-closure-2026-11-05.md`, section 3, point 1), and the team's own integral clause stood on `Integral` until Ryu removed it on 2009-04-17 to satisfy the new checker (`anyintegral-comprises-ways.md`, section 4).

Item 711 concerns constants, not the shape of the types. It names P-174 as the decision that it would change, and the reasons of P-174 (numerals exist only at compile time, coercions do not chain) are not argued against.

Its authority is P-208 itself: both items say "Default, the coordinator's reading of P-208, not his word". The review's sorting too: "The line is P-208's" (section 1). So the review cannot be used as evidence for P-208 without going in a circle.

## 2. ZZ128

### Defined, or an example?

Both, in two chapters.

- **Defined as a type.** `Specification/basic/types-vals-vars.tex:600-604`: "fixed-size representations for integers including the types ℤ8, ℤ16, ℤ32, ℤ64, ℤ128, their unsigned equivalents ℕ8, ℕ16, ℕ32, ℕ64, ℕ128". The Working Draft has the same (`Specification-1.0-frozen/basic/types-vals-vars.tex:512-516`), and so has the team's restart of 2012 (`Documentation/Specification/Prose/Language/types.tick:988-992`). The 1.0 release of 2008 does not name it (`reviews/specified-types-inventory-2026-12-17.md`, section 1).
- **An example.** The coercion chapter's `f(z: ZZ64)` beside `f(z: ZZ128)` (`Specification/basic/conversions-coercions.tex`, "Coercion Resolution"; R-394, F-272).
- The revival's own chapter `basic-lib/basic-integers.tex:19-31` names four fixed-size types only. The inventory reads it as describing what the library declares, not as taking the others back.

The curator's recollection is right, and P-208's example is not a type that only a user would want. The special-cases review does not mention the type list, nor R-1527. Item 710 calls `ZZ128` "a program's".

### In the library, the prelude, the papers

- Declared nowhere. R-1527: "`ZZ128` is undefined."
- No paper that the inventory cites names it. The team's unboxing sketch gives any width over 64 bits two or more `long`s, "JJ", but its integers stop at 64 (inventory, sections 1 and 2.2).

### What was prototyped

- September 2026: the coercion example, with its three traits renamed `S32`, `S64`, `S128` (F-272; `compile-ladder/rung-interp-coercion/SKEPTIC.md:187`). It holds no 128-bit arithmetic.
- 2026-12-22: `perf-probes/user-zz128/`, a program's own value object of two halves, on both paths. 45 of 76 checks right (F-597).
- No report holds an earlier prototype of the type. The nearest earlier one is `CC64`.

### What was planned, and when

- P-196 (2026-12-17): the 8- and 16-bit types now; the table of representations designed against every specified type. The coordinator told the curator on that day that the 128-bit types "go on the list too" (transcript, 2026-12-17T07:41:25Z).
- `representation-design/01-table-and-codegen.md`, 2.1: `ZZ128` and `NN128` are two `long`s, "JJ, their results by the carrier". Rung C1 writes the shape of such a row and builds none (`reviews/representation-design-types-2026-12-22.md`, finding 3).
- `reviews/binary-word-link-design-2026-12-18.md`, section 9: "Later, each its own rung: ... the 128-bit types, with `BinaryWord[\7\]`".
- PLAN has no line for them (searched for "128" and "R-1527"). No report ties them to the work on vectors.

### What blocks it

- Not the type itself: boxed, it runs today (F-597).
- Speed: a value of two JVM fields. In `representation-design/00-rungs.md`: C2b (arithmetic on several slots), C4 (returning them, "the carrier"), C6 (fields). Rungs of batches B3 and B4.
- Arrays: rung L4b, the store for several slots, B8. No JVM access of 128 bits is indivisible (`02-loader-pass.md:227`), so racing writes of one element wait for the curator's answer A4.
- The binary words do not block it. The dependence runs the other way: the words stop at 64 bits "until `ZZ128` and `NN128` exist" (link design, 3.1), so that every word has a number to read it as.
- The checker's time: four types built like the small ones add 316 million nodes to the checker's walk of the library, 10 million after a designed patch, which "comes before a rung that adds a number type" (PLAN, "The checker's growth with the library").
- The edits: each new library number type changes the checker's list and about a dozen other places (`reviews/architecture-debt-2026-12-22/checker.md`, finding 8; F-519; `rung-library-small-integer-types/REPORT.md`, section 1).
- As a library type `ZZ128` joins `AnyIntegral`'s list, as the four small types did. So for `ZZ128` the closed list is no obstacle. It is one only for integers that the specification does not name.
- Inferred: by P-192's rule a `value object ZZ128(hi: ZZ64, lo: NN64)` gets the layout JJ with no row of its own. So after C2b, C4, C6 and L4b the library could write it in Fortress, by a program's means. No report says this. The design plans a row.

## 3. CC64

### What it proves

- P-192 makes `value object CC64(re: RR64, im: RR64)` the test of the representation work: it succeeds when `CC64` runs as the native types run. The words are the curator's: "so that it is not reserved only for the known library types" (history of P-192).
- Today, boxed, both stress programs pass on both paths, in plain arrays, with no trait declared (F-511; `cc64-stress/REPORT.md`, sections 2 to 4).
- It takes numerals by its own coercion, minus included (`ProjectFortress/tests/NumeralStaticDesignWalk.fss`, `compiler_tests/NumeralStaticDesignCompiled.fss`; P-174).
- With `Number` and `MultiplicativeRing[\CC64\]` it can be built, written and read as the element of a `Vector` and a `Matrix` (F-510). So `Number`'s opening does its work.

### What it leaves unproved for an integer like ZZ128

- That a vector's `+` works: R-1356, open, for both.
- `SUM` at its own type: R-436, open, for both. The stress programs sum `ZZ32` and `RR64` only.
- A place below `Integral` and the closed `AnyIntegral`; counts and exponents (R-1625).
- An order; coercions from eight narrower integers and `=` with each; promotion.
- Bounds: a numeral out of range, the least value, overflow. Its parts are floats, so nothing is out of range.
- A computed whole constant, `3 + 4` (R-1624).
- Two unlike halves, one signed and one unsigned. Both `long`s, so the slots are the easy part. The operators must carry from one half to the other.
- The second stress test, `CC64` and a quaternion in `Vector` and `Matrix`, is planned (PLAN:124). It needs a factory that reads the element's bound instead of the list of eight types (F-229, R-729).

## 4. Coverage

### Sentence by sentence

| | decided already by | goes further | contradicts |
|---|---|---|---|
| S1, built by the same means | P-201: the numbers rest on the words, with their meaning added by types; its source says "defined by libraries coded entirely in Fortress". P-27: how the library grows | Yes. It states as a fact what is an aim: today a library number type needs Java and Scala edits | P-58 and P-178 as fact: the numbers' operations are native. The specification's FAQ: the "Core Library cannot be written in real Fortress" |
| S2, whatever the library defines | P-160 (a number type), P-174 and P-176 (numerals), P-192 (representation, arrays) | Yes: "whatever" reaches integers, constants, sums, vectors' factories, norms | P-44 (integers closed). P-174 (a constant such as `3 + 4` reaches a program's type only by its default type; no sign). P-165's default, the norm at eight types |
| S3, the JVM's needs stay | P-58, P-178, P-191, P-192, P-190's exception for native bindings | No. It gives no test of "necessary" | none |
| S4, no special cases in the core | P-190 for named functions. P-192: "never by the name of a class or a function", for representation. P-198 and P-204 against scattered special cases | Yes: to the checker's rules for types, which none of these names | P-44 and P-174, if read as a ban. P-156 (a tuple of `Index`), P-168 (`===`) and P-173 (the default types) are special rules by the curator's decision; the review files them as necessary |
| S5, the premise | the curator's words of 12:04 UTC (history). The specification: "growable language" (`preliminaries/intro/philosophy.tex:20`), and as much as possible in libraries (`overview.tex`, "Features for Library Development") | | none |

P-26, P-37, P-193, P-196 and P-202 do not decide any sentence. P-196 bears on the example: the lines that it cites for `ZZ8` to `NN16` name `ZZ128` too. P-77 is neutral: a range refuses `ZZ64` as it refuses a program's integer. P-43 is the cause of several lists (point 5), not a rule against openness.

### The reverse: what no other entry gives

1. **How the checker learns what a number type can hold.** The checker keeps lists of the library's number types: their ranges, which take a signed constant, which take a constant exactly (special-cases review, places 21 to 25). No entry says whether they stay. P-174 gives a program's type the means, a `where` clause on its coercion, and does not say that the library uses it too. P-204 says one place, not which. Two documents of the same day disagree: the debt review moves the list into the new table (`checker.md`, finding 8; RANKED item 12); the rung table forbids it and cites P-208 alone (`representation-design/00-rungs.md:40`). Rung C1 is in the first batch of the representation work, so this must be decided at the next planning. Items 710 and 711 do not ask it directly.
2. **A library body that lists the library's types needs an `else`.** F-597 states it as the mistake to avoid. No entry makes it a rule.
3. **Which integers a program may add.** P-44 decides that the list is closed and that the hole stays. It does not say whether a program's own integer is wanted. P-160 says so for numbers.

What cites P-208 today: rung C1's row, PLAN:202, items 710 to 712, F-598, and the two reviews of 2026-12-22. If the entry goes, C1's row needs another ground.

### For the entry

- It is the only entry on the checker's rules for types. P-190 speaks of functions, P-192 of layouts.
- The checker, its desugarers and walk held one quoted name of a number type in the team's last tree, and 143 now (F-598). Five of the checker's cases came with the numerals in November and December. No entry decided most of these lists.
- Without a word on it, the table would give the list a permanent home (review, section 4).
- Two wrong results come from it with no message at compile time: `seven() = 3 + 4` is `false` (R-1624), and a program's integer as an exponent dies at run time (R-1625).

### Against it

- As a flat rule it contradicts P-44 and P-174, which the curator decided with reasons, and it says nothing of them.
- S1 is not true of the tree, and S2's example is a type that the specification gives to the library.
- What is right in it is in P-160, P-174, P-190, P-192, P-198, P-201 and P-204, each with its limits. P-208 drops the limits.
- It puts causes together that end in different ways (point 5).
- None of its forms is the curator's meaning, by the curator's own words in the entry's history: of the first, absolute form, "You start to sound dogmatic where I meant to be pragmatic" (12:14:22 UTC); of the softened one, "P208 isn't what I meant" (12:23:47). At 15:38 the curator declined to sign the present one.

## 5. The 47 places

Classes are the review's; the sorting by entry is mine, from the entries that the review and the reports cite.

### Necessary, on an entry's reason: 11

3 and 16 (P-174), 8 (P-156), 9 and 14 (P-173), 10 and 19 (P-168), 15 (P-40, P-174), 17 and 18 (P-178, P-201), 20 (P-58). Of these, 18 is temporary by the review's own words: built on the binary words, a number type could have a parameter like any other.

### Necessary, on the specification or the team's code, with no entry: 9

1, 2, 4, 5, 6, 7, 11, 12, 13.

### The 15 special cases

| place | what | decided? | ends with |
|---|---|---|---|
| 21, 22 | computed and negative constants | P-174 as it stands. The compiled path departs from it (R-1624) | item 711 |
| 25 | a quotient rounds once at a float | P-172, P-173. A program's float loses nothing | nothing |
| 23 | the integers' ranges, in three tables | nobody. P-173 asks for the refusal, not for a table | the open decision above |
| 24 | a number inside a numeral coercion | P-174 decides against it: a defect (R-1627) | its repair |
| 26 | an array type told by its first letters | nobody; the team's | its repair |
| 27 | unboxed values only from the table | P-192 decides the end | the representation work: C2b, C4, C6, L4b |
| 28 | five objects read as their trait, walk only | P-12's consequence | walk running the checker, after the switch-over |
| 29 | the zero and one of `SUM`, `PROD` | P-78: fails "until the specification's `HasIdentity` is built" | the design of the algebra (P-28; PLAN:212) |
| 30 | vector factories at eight types | no entry. It follows from the flat types and F-151's bound; a factory by the bound is planned (PLAN:124) | R-1356, R-729; no batch |
| 31 | `AnyIntegral` closed | P-44 | item 710 |
| 32 | counts and exponents by a list | nobody | an `else` (R-1625) |
| 33 | the norm at eight types | a default of the coordinator's that waits for the curator (P-165) | the curator's answer |
| 34 | `BIG BITXOR` at `ZZ32` | nobody; the team's | nothing planned |
| 35 | ranges over `ZZ32` | P-77 | stands |

### The 12 leftovers

- Representation work: 41 (C1), 36 (K5 and C8, or RANKED item 7), 46 (L4a). 42 is to be fixed before C1 (R-1495).
- Switch-over and the prelude's end: 37, 43, 45 (P-37).
- Dead code: 44 (F-502), 47 (P-174).
- Nobody decided: 38, 39, 40.

### What follows for "concessions until the representation work"

- True of 27, 36, 41, 42 and 46, and through the binary words of 18: six places of 47.
- Not true of the numerals (21 to 25), whose cause is the rule for numerals, nor of the library's lists (29 to 32), whose causes are the flat types, the missing algebra and P-44.
- Nobody decided: 23, 26, 32, 34, 38, 39, 40, and 30 as a list.

## 6. Open: no report answers

1. Whether walk and the checker take the library with `AnyIntegral` open, by either way, on today's tree. The last run is of 2026-10-24.
2. Whether the operators between arrays and numbers still lean on the clause (inferred: no).
3. When the 128-bit types are built, and whether they need a row in the table or only P-192's rule.
4. Whether a program's own integer type, one that the specification does not name, is wanted.
5. Where the integers' ranges live: the table, or each type's coercion.
6. Where the plan to add `ZZ128` "when we go to vectors" was made, and what the earlier prototype was. The record holds neither; the transcripts may.
