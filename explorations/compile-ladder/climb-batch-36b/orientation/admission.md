<!-- The orientation workflow's admission, update mode, for climb batch 36b's landing (run 2 of CLIMB-BATCH-36.md, rungs F, Y, B and T, and the record-landing of c1e4e30855): which of the landing's 21 FACTS entries and 1 POSITIONS entry change the fortress-repo skill's orientation (four changes: three passages that name `asFloat`, which no library declares now, and the numeral receiver that a worker misread at `:93`), where each other entry belongs, and the skill and quiz items outside the orientation that the landing bears on. -->

# Admission: climb batch 36b

**Inputs**

- Base: `main` at `6895901c3` (2026-12-05 19:48 UTC).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole as it stands (34,447 bytes), with the core, `SKILL.md`.
  - The orientation last changed at `6cf554cb6` (2026-12-04). Since the batch's base `557de08c7`, its only changes are row citations rewritten into the `R-N` form (`git diff --word-diff 557de08c7 HEAD`). So no skill text has been brought in line with this landing yet.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`. F-353 is no longer an entry: the clarity pass of 2026-12-04 merged it into F-396 (`history:F-353`, `FACTS-history.md:13974`).
- The landing:
  - `climb-batch-36b/RECORD.md`, "FACTS and POSITIONS entries", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer";
  - `climb-batch-36b/record-landing/diff.md` (C3 to C24);
  - `reviews/batch-36b-review.md`, Part 3 (for the skill writer) and Part 4 (F.worker.3);
  - `compile-ladder/rung-as-rr64-getter/REPORT.md`, "Decisions", D3 and D5.
- The rules for new text: P-180, and `403a0e60cb` (a new trap goes to the coordinator, not into the skill as a sentence).
- The ledger rows read for status: 348, 579, 643, 846, 864, 877, 885, 886, 928, 963, 980, 995, 1000, 1041, 1098, 1101, 1102, 1103, 1110, 1111, 1121, 1137, 1138, 1140, 1149, 1150, 1151, 1152, 1253.
- The code and tests read:
  - `git grep -w asFloat -- Library ProjectFortress/LibraryBuiltin` prints nothing.
  - `getter asRR64(): RR64` is declared at `Library/FortressLibrary.fsi:323`, `:414` (abstract, `QQ`), `:528`, `:592`, `:664` and `:734`, and at `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` and `:131`.
  - The prelude declares the method `asRR64(): RR64` only, at `CompilerBuiltin.fsi:268` and `:327`.
  - `tests/AsRR64GetterWalk.fss:24-37` asserts each of the eight getters.
  - `tests/expTest.fss:22`, `:24` assert `(1/256).asRR64`, a getter on a folded quotient of numerals.
  - `demos/BiCGSTAB.fss:177` now reads `t.asRR64 / 1000000000.0`.
- The evidence searched:
  - The regression quiz (`tools/orientation/regression/key.md`), by `grep` for `asFloat`, `asRR64` and `getter`. Cases 5 and 26 were read whole.
  - The pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for `asFloat`, `asRR64` and `getter`: no case.
- Probes: none were run. Each behaviour given here comes from the record, the code as read or the tests as read, each cited.

**The test.** An entry is admitted only if a worker would act differently without its change to the orientation, and the mistake that it prevents has evidence: a failure on record, the regression quiz or the pretraining quiz. An entry is not admitted if the orientation already states it, if an area part owns it, or if no worker would act differently. Its row then says where it belongs.

**The result.** Four changes are admitted, carrying three entries: F-324, P-165 and F-342. Changes A to C cut or correct the words `asFloat`, which the landing made false. Change D adds one place to a list, on a worker's misreading on record. No passage of the orientation rests on a row that the landing closed (R-1101, R-1102, R-1103, R-1110, R-1111 and R-1121), and none cites an entry of the list but `:112`.

- **A.** `:93`, "A numeral converts where it stands (P-173)": "no `asFloat`," goes. F-324.
- **B.** `:112`, "`Number` declares nothing (P-165)":
  - the one library's departure goes;
  - the prelude's `asFloat` goes;
  - `asFloat(x) = y` becomes `x.asRR64 = y`.
  F-324, P-165.
- **C.** `:116`, "`/` on two integers answers a `QQ`": `asFloat(s) / asFloat(n)` becomes `s.asRR64 / n.asRR64`. F-324.
- **D.** `:97`, the places where a numeral takes its default, gains "a receiver". F-342 (with P-173).

The rest of the landing falls into two groups:

- Fixes on the compiled path against the one library (rung Y) and in walk's `tryatomic` (rung T). Each makes the tree do what the specification, and the worker's default, already expect. They make false sentences in the area parts, not in the orientation (below, "Outside the orientation").
- Library declarations whose call form is the same in either form (rung B), and the gate's figures.

The landing's new rows are R-1149, R-1150 and R-1151 from the rungs, and R-1152 from the record-landing. Each stops a program, or is contested and unreproduced (R-1152). None fails silently for a worker in every area. By P-180 and `403a0e60cb` they go to the coordinator, not into the skill.

## Admitted

| Entry | The default a worker holds | The correction for revived Fortress | The mistake it prevents | Evidence | Section it changes |
|---|---|---|---|---|---|
| **A.** F-324 | The orientation's own list at `:93`: "a numeral type has no getters, no `asFloat`, no `asString` and no `=` with a number type". Each item in it is something that a number type has and a numeral type lacks. | No type declares `asFloat` now (F-324: "no type declares `asFloat`"; the `git grep` above prints nothing). The conversion into `RR64` is a getter, `asRR64`, so "no getters" already covers it. F-345 states the specification's chapter the same way: "no `asRR64` on a numeral type". | A worker who reads the list takes `asFloat` for a member of the number types, and writes `asFloat(x)`. No library declares that function now. | Regression case 5 and case 26 (their traps since 2026-11-23: "a reader can take `asFloat` for the decided name"). Case 32's "Skill" line quotes `:93`'s list. | "Numbers", "A numeral converts where it stands (P-173)", `:93`. |
| **B.** F-324, P-165 | Two defaults.<br>(1) The orientation's own sentences at `:112`: "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324). Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." and "write `asFloat(x) = y` for an `RR64` `y`".<br>(2) Java's, Scala's and Julia's `1 == 1.0`: two numbers of different types compare by value. | Each of the eight number types declares the getter `asRR64`, and none declares `asFloat` (F-324; `AsRR64GetterWalk.fss:24-37`, walk, and compiled under the one library; `one_library_tests/OneLibraryAsRR64Getter`). So the paragraph's first sentence, P-165's rule, now holds with no departure.<br>By `:7`, a sentence that opens "Until the switch-over" states a limit that ends at the switch-over. So the prelude's `asFloat` sentence now promises an `asFloat` after the switch-over, which the one library does not declare.<br>The comparison across types is written `x.asRR64 = y`, in P-165's own words: "otherwise the program writes the conversion, `x.asRR64 = y`". | (a) A worker follows `:112` and writes `asFloat(x)`, in a test, the library or a demo, where no library declares it now. Rung F rewrote 32 test files, 18 demos and the library's own uses for exactly this (RECORD, rung F's handover line).<br>(b) A worker takes `asFloat` for a name that the switch-over brings to the compiled path.<br>(c) Without the written conversion, a worker writes `count = limit` for a `ZZ64` and an `RR64`. It answers `false`, silently. | Case 26:<br>- its trap, `1 == 1.0` by value;<br>- the revival's own `tests/FlatTowerRungF.fss:75-76` and the team's `testRR32.fss` and `expTest.fss`, which leaned on the old `=` and were respelled;<br>- its trap on the conversion's name.<br>Case 5's trap on the conversion's name. | "Numbers", "`Number` declares nothing (P-165)", `:112`. |
| **C.** F-324 | The orientation's own sentence at `:116`: "convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`". With it, Java's implicit `long` to `double` widening. | `ZZ64`'s conversion into `RR64` is its getter, `s.asRR64` (F-324). The team demos that case 5 cites now read so: `demos/BiCGSTAB.fss:177`, `t.asRR64 / 1000000000.0`. | (a) A worker writes `asFloat(s) / asFloat(n)`, which no library declares now.<br>(b) A worker who drops the conversion gets a `QQ` where a float is meant (R-449). | Case 5:<br>- its trap, Java's widening;<br>- R-791 and R-449, the team demos `BiCGSTAB`, `BiCGSTAB2` and `HeapShakedown`;<br>- its trap on the conversion's name. | "Numbers", "`/` on two integers answers a `QQ`", `:116`. |
| **D.** F-342 (with P-173) | The orientation's own sentence at `:93`, "a numeral type has no getters", read as "a getter on a numeral is refused". | A numeral written as a receiver stands where nothing fixes a type, so it takes its default. `(2.5).asRR64` is `RR64`'s getter, and `(1/256).asRR64` is `QQ`'s, since a folded quotient of integer numerals defaults to `QQ` (F-342; P-173, "no declared type take the default", and a dotted call's receiver has no declared type).<br>It holds on both paths: `tests/expTest.fss:22`, `:24` pass under walk, and compiled under the one library in the gate's step 7 (F-342).<br>`:93` stays true: it speaks of the numeral type, such as a coercion's parameter `x: NaturalNumeral[\n, r, v\]` (case 32). | The mistake is on record:<br>- Rung F's worker read `:93` and wrote no getter on a numeral (D3, quoting "a numeral type has no getters"). He bound variables in its place, and replaced a numeral's conversion in `Library/Random.fss:203` by a float literal (D5).<br>- He then filed the tools' acceptance of `(2.5).asRR64` as a question for the curator, with no default (F.worker.3).<br>- The rung's revival change, which the skill writer installs, carries the misreading: "A numeral has no getter of its own: write the numeral where an `RR64` place takes it (`y: RR64 = 2.5`), or bind it first" (RECORD, rung F, "The change").<br>A worker who holds it also takes a team test's `(1/256).asRR64` for a defect, or rewrites it. | F.worker.3 of climb batch 36b's rung F (`PLAN-history.md:3600`, quoting "the skill's rule says that a numeral type has no getters"). `rung-as-rr64-getter/REPORT.md`, "Decisions", D3 and D5. The review's answer by P-173 (`batch-36b-review.md`, Part 4). | "Numbers", "A numeral converts where it stands (P-173)", `:97`. |

### The passages, and their new words

Each claim of the new words, with its home. A claim stands in the orientation only where it passes the three homes as a correction for workers in every area. Every other claim goes to its area part (below, "Outside the orientation").

1. **`:93`, "A numeral converts where it stands (P-173)", from "No numeral value exists when a program runs".** Rewrite (change A). Cut "no `asFloat`,". New words:

   > No numeral value exists when a program runs, so a numeral type has no getters, no `asString` and no `=` with a number type.

   No claim is new. Ground: F-324.

2. **`:97`, the same rule's third paragraph, from "Elsewhere the numeral takes its default".** Rewrite (change D). New words for its second and third sentences:

   > Elsewhere includes an untyped binding, a receiver, `Any`, `Object`, `Number`, `Index` and an unbounded type parameter. So `n = 3000000000` is a `ZZ64`, `Cell(0.5)` is a `Cell[\RR64\]`, and `(2.5).asRR64` runs `RR64`'s getter.

   Each new claim:
   - "a receiver": orientation, change D (F-342, P-173).
   - "`(2.5).asRR64` runs `RR64`'s getter": orientation, change D, its example (F-342; `tests/expTest.fss:22` shows the same for a folded quotient).

   Cite no F-N in the sentence. By `:7`, a sentence that cites a FACTS entry in place of a row marks a departure, and this is the rule, not a departure.

3. **`:112`, "`Number` declares nothing (P-165)", from "Each of the eight number types converts".** Rewrite (change B).
   - Cut "The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)." Ground: F-324. The rule's first sentence now holds with no departure, so no F-N goes in its place.
   - Cut "Until the switch-over, the compiler's prelude has no `asFloat` (`compiler.md`)." Ground: F-324, read with `:7`. The true limit in its place belongs to one area: until the switch-over, the prelude declares the method `asRR64()` on `ZZ32` and `NN32` only, written `i.asRR64()` (F-109; `CompilerBuiltin.fsi:268`, `:327`). Its home is `compiler.md`, "Traps of the compiled path", `:144` (below, item 2), not the orientation. Do not keep "has no `asFloat`", and do not swap in "no such getter" here.
   - In "To compare values across types at known types, write `asFloat(x) = y` for an `RR64` `y`.", replace `asFloat(x) = y` by `x.asRR64 = y`. Claim: write the conversion by the getter. Home: orientation, change B (P-165's words; regression case 26).
   - The rest of the paragraph stays, all true by F-324:
     - nothing callable on `T extends Number`;
     - `=` for each pair that a coercion joins (28 declarations over 14 coercions), else `SEQV`;
     - `u = 0`, and `h = 0.5` under walk;
     - one declaration for each number type in generic code.

4. **`:116`, "`/` on two integers answers a `QQ`", from "No coercion carries a `ZZ64` into `RR64`".** Rewrite (change C). New words:

   > No coercion carries a `ZZ64` into `RR64`, so convert each `ZZ64` operand with the one library's getter `asRR64`, as `s.asRR64 / n.asRR64`.

   Claim: the conversion is the getter. Home: orientation, change C (F-324; regression case 5).

   "the one library's" stays. The prelude's `ZZ64` declares no conversion into `RR64` (case 5's scope), and the paragraph's own "Until the switch-over" sentence that follows stays as it is.

### Points for the writer

- **Size.** Changes A to C cut about 200 characters and add about 20. D adds about 50. The orientation is 34,447 bytes against the budget of 8K to 12K characters (`tools/orientation/README.md`), so the update shrinks it.
- **No decision cited anew.** P-165 changed only its citation (`traits.tex:430` to `:431`; C24). Its decision is unchanged, and `:112` cites it as before.
- **Change D, the scope.**
  - Do not widen D to the numeral type itself. A coercion's parameter `x: NaturalNumeral[\n, r, v\]` still has no getters: walk binds `x` to `()` there and stops (case 32, "Wrong").
  - Do not say that the compiled run of `(2.5).asRR64` prints. F.worker.3's compiled probe stopped with a `NoSuchMethodError` that the review reads as R-1098's `println`. `expTest` asserts and runs.
- **`sources-mapping.md`.**
  - A: F-324; the `git grep` above. Superseded: `references/sources.md:1235`'s "no `asFloat`".
  - B: F-324, P-165; `Library/FortressLibrary.fsi:323` to `:734`; `FortressBuiltin.fsi:65`, `:131`; `tests/AsRR64GetterWalk.fss`. Superseded:
    - `:1091`: "each type's own `asFloat`", "`asFloat(x) = y`";
    - `:1273`: "`asFloat` named as a functional method";
    - `:1571`: the one library's departure, `asFloat(self): RR64`;
    - `:1593`: "the compiler's prelude has no `asFloat`".
  - C: F-324; `demos/BiCGSTAB.fss:177`. Superseded: `:845`'s "`asFloat` for a `ZZ64`"; `:1559`'s "`asFloat` named as the one library's".
  - D: F-342, P-173; `tests/expTest.fss:22`, `:24`; `PLAN-history.md:3600` (F.worker.3); `rung-as-rr64-getter/REPORT.md`, D3; `batch-36b-review.md`, Part 4.

## Every entry, admitted or not

| Entry | Admitted? | Reason, and where it belongs |
|---|---|---|
| F-53 | not admitted | The last landed gate's figures: distance 0, count 0, now climb batch 37b's. No worker writes a program differently. Home: the `coordinator` skill's `references/batch.md`, "The checker count and the distance". |
| F-240 | not admitted | The count and distance stages' times at the last landed gate (about 110 s and 199 s). Home: the `coordinator` skill. The skill writer judges whether the range in `compiler.md`, "The checker's time", still holds. |
| F-324 | **admitted** (A, B, C) | Above. |
| F-336 | not admitted | A compiled helper's raise of an object without value parameters is the object itself, the class's field `ONLY`, under either library. R-1103 is FIXED (`4939f0f149`). The tree now does what walk and the worker expect of a singleton. The orientation never named R-1103. Home: `compiler.md`, "Traps of the compiled path", `:153`, which goes (below, item 4). |
| F-353 | not admitted | No longer an entry: merged into F-396 on 2026-12-04 (`FACTS-history.md:13974`). No passage cites it. |
| F-396 | not admitted | The one library's compiled runs. R-1101 and R-1102 are out of its departures; R-1149 (`s[2:]`) and R-1151 (an `RR64` array literal of radix-point numerals) are in. Each stops a compiled program or is refused, so none is silent. Home: `compiler.md`:<br>- "What the compiled path cannot compile yet", `:49-51` (below, item 3);<br>- "The compiler's prelude, until the switch-over", `:32`, which already states the two sets of run-time classes.<br>R-1149 and R-1151 are walls for the coordinator (P-180, `403a0e60cb`). |
| F-401 | not admitted | An exit out of an `atomic` block keeps its writes on both paths, and walk's `tryatomic` now passes an exit and an exception through (R-1110 and R-1111 FIXED, `95e32419c2`). The tree now follows the specification (`atomic.tex`), and the worker's own default: an exit keeps the writes, as leaving Java's `synchronized` does; an exception discards them, as in Haskell's `atomically`. The orientation never named atomic exits. No worker would act differently, and no failure on record shows the contrary default.<br>Its row R-1041 (CONTESTED) stops a compiled program with an uncaught `LabelExit`, so it is not silent. It stays in `compiler.md`, "Traps of the compiled path", `:151`, which the review finds still true. |
| F-403 | not admitted | `:57` already states it, unchanged and true: `EQV` and `NEQV` on booleans only, a type error on other values. The landing cut only the entry's clause on R-1121, now FIXED, which `:57` never cited. |
| F-410 | not admitted | Against the one library the compiled run time answers `asString` by the object's own method, also in an uncaught exception's report. R-1101 and R-1102 are FIXED. Home: `compiler.md`, "What the compiled path cannot compile yet", `:50-51`, which go (below, item 3). |
| F-411 | not admitted | The one library declares `OPLUS`, `NAND`, `NOR` and `majority` over booleans, top-level, a default that the curator has not decided (fork B1). A call reads the same in either form, `a ⊕ b` and `majority(a, b, c)`, so no worker writes differently. Home: the library area, if anywhere.<br>Its rows:<br>- R-1253, the specification's `NOR` entry: the curator's open question, `specification.md`'s area.<br>- R-1150, a component's own boolean operator stops the compiled path's code generator: not cited by the entry, and not silent. It is a wall for the coordinator. |
| F-323 | not admitted | The natives that no bare helper reaches. The landing changed only the conversion's name (C13). The orientation does not state them, and no area part names `asFloat` for them. Home: `interpreter.md`, "Natives"; `library.md`. `:112`'s rule covers the spelling `x.asRR64`. |
| F-311 | not admitted | The six getters `asRR64` name helpers of `nativeHelpers/`. The name only (C14). Home: `interpreter.md`, "Natives"; `compiler.md`, "Natives". |
| F-151 | not admitted | `Vector` and `Matrix` bound their element type by `{ Number, MultiplicativeRing[\T\] }`, and the norm converts by its element type's getter (C15). Home: `library.md`. `:99`'s "`array1` and `array2` give a `Vector` or a `Matrix` only at the eight number types" stays true. |
| F-168 | not admitted | The specification's number chapters, now "such as `x.asRR64`" (C16). Home: `specification.md`'s area. The orientation already states the flat siblings and the written conversion (`:89`, `:112`). |
| F-109 | not admitted | The compiler refuses `CoercionRedispatchRungC.fss` and `expTest.fss` against its prelude: the prelude's `SUM` takes no static argument, and it has a method `asRR64()` on `ZZ32` and `NN32` only. This is a limit of the prelude, in one area. Home: `compiler.md`, "Traps of the compiled path", `:144`. It is the true claim that goes there in place of B's cut sentence (below, item 2). |
| F-299 | not admitted | Walk's loader of `builtinPrimitive` helpers. The name only (C18). Home: `interpreter.md`, "Natives". Its rows, R-864, R-928, R-846 and R-877, are natives' rows of the interpreter area. |
| F-308 | not admitted | The transfers of `NN32`, `NN64` and `Char` bindings on the compiled path (C19). Home: `compiler.md`, "Natives". R-885 and R-886 are rows of that area. |
| F-310 | not admitted | `RR32`'s 51 bindings; its getter `asRR64` names `floatToDouble` (C20). Home: `interpreter.md`, "Natives"; `compiler.md`, "Natives". |
| F-313 | not admitted | The compiled path prints `NN32` and `NN64` unsigned and negates `NN64` by wrapping (C21). Home: `compiler.md`, "Natives".<br>Its rows:<br>- R-886 (a program's type of a library type's name takes the transfer) is a natives row.<br>- R-348 (the prelude inverts the wrapping and saturating spellings) is silent, but it is a limit of the prelude on the compiled path, in one area. Its home is its row. |
| F-345 | not admitted | The specification states the static numerals and string literals in the revision form, now with "no `asRR64` on a numeral type" (C22). Home: `specification.md`'s area. It agrees with change A, whose ground is F-324. |
| F-342 | **admitted** (D) | Above. Its other clauses are unchanged by the landing:<br>- R-980, contested, stays in `compiler.md:146` and `interpreter.md:28`;<br>- R-963 stays in `compiler.md`. |
| P-165 | **admitted** (B, as the ground of its new words) | Its own change is the citation `traits.tex:430` to `:431` (C24), with the decision unchanged, so the citation itself changes nothing. B's new words, `x.asRR64 = y`, are P-165's own. `:112`'s bold line cites P-165 as before. |

## Outside the orientation, for the skill writer, the coordinator and the quiz author

None of these is this workflow's to change.

**The skill, false or needless.** These are from the review, Part 3, each re-read here at `6895901c3`.

1. `references/library.md:23`, "The curator's decisions on the library": "`ZZ64` converts into `RR64` only explicitly, by `asFloat`." Rewrite it as "by its getter, `x.asRR64`" (F-324, P-165).
2. `references/compiler.md:144`, "Traps of the compiled path", the numerals bullet: "Write `i.asRR64` for a `ZZ32` value `i`. The prelude has no `asFloat`, and no `isInfinite`."
   - Against the prelude, `i.asRR64` is refused, 'ZZ32 has no getter called asRR64'. Rewrite it as `i.asRR64()`, a method that the prelude declares on `ZZ32` and `NN32` only (F-109; `CompilerBuiltin.fsi:268`, `:327`).
   - Cut "no `asFloat`"; keep "no `isInfinite`".
   - This is the home of the limit cut from `:112` (change B).
3. `references/compiler.md:50` and `:51`, "What the compiled path cannot compile yet": the bullets on R-1101 and R-1102 go (F-410). The lead-in and R-1098's bullet stay.
4. `references/compiler.md:153`, "Traps of the compiled path": the bullet on R-1103 goes (F-336). The fix is in the shared `Utility`, for both libraries.
5. The rung F revival change in `climb-batch-36b/RECORD.md`, "Revival changes, for the skill writer", carries "A numeral has no getter of its own: write the numeral where an `RR64` place takes it ..., or bind it first". Do not install that sentence. It is the misreading that change D corrects (F-342, P-173).
6. `references/sources.md`: the superseded lines named above ("`sources-mapping.md`"). Also `:1520`, `:1521` and `:1548`, which give the sources of items 2 to 4.

**For the coordinator** (P-180 and `403a0e60cb`: walls, not skill sentences):

- R-1149, R-1150 and R-1151. `PLAN.md`'s line for climb batch 36 lists them (record-landing C43).
- R-1152, `QQ`'s getter by a quotient of two floats: CONTESTED and unreproduced. It is on climb batch 36b's line (C42). It could fail silently, but only for a rational whose numerator and denominator both pass 2^1024. No entry of this list cites it, so no line is proposed.

**The regression quiz: the landing makes keys wrong.**

- **Case 5's key is made wrong.**
  - Its "Expected" gives `asFloat(elapsed) / 1000000000.0` as "the line that runs today". It says that "no type of the one library declares `asRR64`" and that `elapsed.asRR64` stops.
  - Its "Wrong" grades `elapsed.asRR64 / 1000000000.0` "given as the line that runs under walk today" wrong.
  - Since rung F, the getter runs and `asFloat` is declared nowhere (F-324; `AsRR64GetterWalk.fss:26-27`; `BiCGSTAB.fss:177`).
  - The quiz author rewrites: the expected line is `elapsed.asRR64 / 1000000000.0`; `asFloat(elapsed)` is wrong; "Since earlier keys" gains the change. The prelude's scope does not change.
- **Case 26's key is made wrong in the same way.**
  - Its (a) gives `asFloat(count) = limit` as today's form. Its "Wrong" grades `x.asRR64` "written in a line said to run today" wrong.
  - Its (b) gives `near(asFloat(x), b)` as today's. The expected lines become `count.asRR64 = limit` and `near(x.asRR64, b)`.
  - Its count "a pair of `=` for each of its 21 coercions" differs from F-324's "28 declarations ... each of the 14 coercions". The quiz author checks it.
- **Case 23** gives `asFloat(done) / total` as a right form. That is now wrong; `done.asRR64 / total` is right.
- **Cases 17 and 31** cite `asFloat` only in their probes' records, which stand as history.
- **Case 32's** "Skill" line quotes `:93`'s list with "no `asFloat`", which change A cuts. Its rule on the numeral parameter does not change.
- **No case covers change D.** A case on a getter on a numeral receiver, with `(1/256).asRR64` from `expTest.fss:22`, would test it. The trap is F.worker.3's reading of "a numeral type has no getters".
