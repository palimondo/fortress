<!-- The plan of the re-sort's round-2 chunk "r2-owed" (7 entries of FACTS, from the map's chunks "arrays", "harness", "natives" and "sizes"): landed entries whose mark or pointer lacks the few words of whose a decision is, words that their old lines never held either and that their checks or Fable rulings name as owed, by hand, then the sorting map's lines by map-lines.py; the clarity workflow's re-sort mode reads it, with findings.md beside it. -->

# The plan of the chunk "r2-owed"

Round 2 of the re-sort of FACTS. Its entries come from four chunks of the sorting map (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), each run in `explorations/coordinator/overnight-2026-12-04/runs/chunks/<chunk>/` and landed: arrays at `63c3f1451`, harness at `e1f0ca96b`, natives at `824d9a791`, sizes at `c6645d778`. Each entry landed in the form; what it lacks is the few words beside a mark or a pointer that say whose a decision is, which `judge/R07-pilot-2.md` (section 6, rule 5) makes part of the form. No old line held those words, so the landings cut nothing; the checks and the Fable rulings named each as owed at the next pass. `findings.md` beside this file gives, for each entry, the sentence at issue, the right reading and its ground.

## The entries

- **Landed at round 1:** F-92 and F-93 (arrays), F-237 (harness), F-298 (natives), F-417, F-146 and F-176 (sizes). Each line on `main` is round 1's text, its claims placed as its chunk's `proposals.md` says. Only the sentence that `findings.md` names is at issue.

## Changed since the map's base, `274357bd3`, by more than row citations

- All seven: rewritten by their chunks' round 1 (the commits above). F-92 holds F-421's claim 1 (`CMP` and `LEXICO` at `Unordered`), which natives' step 7 cut from F-421; F-417 holds F-384's claims 2, 4 and 5 (sizes' G4).

## Receivers: entries outside the chunk that take a claim from it

- None.

## Givers: entries outside the chunk that send a claim to it

- None.

## The judges' lines for these entries

- `judge/FJ-arrays.md`, section 5: "'a default he has not decided' beside F-92's and F-93's 'a worker's choice'".
- `tests/harness/gate.md`, "For the applier and the coordinator": "F-237's 'the coordinator's choice' says less than `PLAN.md:498`, which lists the place for the curator as a default not yet decided ('Default: as landed')."
- `tests/natives/gate.md` and `judge/FJ-natives.md`, "For the next passes": "F-298's R-849 as 'the curator's'".
- `judge/FJ-sizes.md`, "For the next pass": "'a default he has not decided' beside F-417's 'the choice of the rung's brief'; R-767's pointer in F-146 and F-176 lacking 'listed for the curator, default deferred' (`PLAN.md:513`), the fact that cost both old readers scenario 5".

## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-92
- The map's line: F-92 · rewritten in place: "the library: order on tuples and comparison values" (owner) · defects: R-511 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-tuples "the library: order on tuples and comparison values", owner F-92 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 511.
- Group of overlap O30, "Inference with coercion and the instance at the bounds": P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587; with F-51 (not in this chunk, chunk inference), F-55 (not in this chunk, chunk inference), F-73 (not in this chunk, chunk inference), F-76 (not in this chunk, chunk overloading), F-78 (not in this chunk, chunk inference), F-84 (not in this chunk, chunk arrays), F-136 (not in this chunk, chunk sizes), F-137 (not in this chunk, chunk inference), F-138 (not in this chunk, chunk integers), F-141 (not in this chunk, chunk inference), F-143 (not in this chunk, chunk inference), F-173 (not in this chunk, chunk inference), F-271 (not in this chunk, chunk inference), F-273 (not in this chunk, chunk inference).
- Group of overlap O102, "Integer division pairs and comparison values": `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`; with F-421 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-21 (not in this chunk, chunk comprises).
- Sent here by the map: claim 1 of F-421 (not in this chunk, chunk natives), subject "the library: order on tuples and comparison values", owner F-92.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-92 "The one library's order operators on pairs and triples bound each element by `StandardPartialOrder`"

Claims:
1. The order operators on pairs and triples bound each element by `StandardPartialOrder`, so walk refuses at the call a tuple with an element of another type. *the library: tuple orders* | property
2. It refuses also where earlier elements decide, as `(1,()) < (2,())`. *the library: tuple orders* | property
3. Numbers of two run-time types at one position are refused, walk taking their join (R-511). *walk: static-argument inference* | defect (R-511)
4. Operands declared with one type convert and compare. *the library: tuple orders* | property
5. Unordered deciding elements give `false`, or `Unordered` for `CMP`. *the library: tuple orders* | property
6. `TupleOrder*`. *the library: tuple orders* | tests

Overlap:
- 1: F-168 (`StandardPartialOrder` in the number chapters, another point). Searched "StandardPartialOrder", "TupleOrder".
- 3: F-137 (R-511, mixed widths at a tuple parameter). Searched "R-511".
- 5: F-319 (a comparison at NaN answers `false`). Searched "Unordered".

Checks: tests found; R-511 NEGATIVE-VERIFIED, agrees (S2). The skill's `revival-changes.md` already states the rule and R-511; a sentence is to be added there and F-92 then leaves FACTS (SC, skill sentences, from the writer of checker-2).

Shape: one subject (the library: tuple orders). Title: elements bounded by `StandardPartialOrder`; the body serves it.

---
~~~

### F-93
- The map's line: F-93 · rewritten in place: "the library: generators and their sizes" (owner) · check: beyond its support.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: L-gens "the library: generators and their sizes", owner F-93 (claims 1, 2, 3, 4, 5, 6).
- Today's checks: beyond its support.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-93 "A generator's size is a counted default on `Generator`"

1. `Generator` gives a generator's size as a counted default, and a type with its own `|self|` keeps it. — *the library: generators and sizes*; kind: **property**; overlap: none found (searched `GeneratorSize`, "counted default", `SimpleIndexValuePairs`); checks: stale: stated as established, where PLAN gives it as a worker's choice (beyond its support).
2. The relational predicate reads neither a size nor an index. — *the library: generators and sizes*; kind: **property**; overlap: F-44 names relational predicates, on `ANDCOND` fusion, not on sizes; checks: sound (scout).
3. `Indexed`'s default index-value pairs keep the indexed value's own indices. — *the library: generators and sizes*; kind: **property**; overlap: none found (searched "index-value", `IndexValuePairsDefault`); checks: sound (scout).
4. Two answers differ from the team's library: `increasing((0#4).reverse)` fails, and the pairs of a value indexed from 5 start at 5. — *the library: generators and sizes*; kind: **property** (a departure from the team's library); overlap: none found (searched `increasing(`); checks: sound (scout).
5. Gated by `tests/GeneratorSize.fss`. — kind: **tests**; checks: test found (scout).
6. Detail in `rung-generator-size/REPORT.md` sections 1 and 6. — kind: **pointer**.

- Shape: one subject (the library: generators and sizes).
- Title: the three properties of claims 1 to 3; the body serves it, and adds the departure (claim 4). Stale finding: the design is a worker's choice, which the entry does not say.
~~~

### F-237
- The map's line: F-237 · rewritten in place: "the checker: well-formedness errors" (owner) · cut: property 6 · defects: R-776 (3) · check: beyond its support · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-wf "the checker: well-formedness errors", owner F-237 (claims 1, 2, 3, 4, 5, 7, 8, 9); H-values "the gate: the values of the checker count and the distance", owner F-53 (claims 6).
- Claims to move out of the entry, by kind: property 6.
- Defect: claim 3, ledger row 776.
- Today's checks: beyond its support.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate cut
  - claim 7: role mechanism, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-237 "The well-formedness walk reports an ill-formed type whose span lies outside ..."

1. The well-formedness walk reports an ill-formed type whose span lies outside the current expression at that expression, so a broken bound of a callee's result type is reported at the call. — *the checker: well-formedness errors*; kind: **property**; overlap: none found (searched `TypeWellFormedChecker`, "ill-formed": F-121 and F-184 use it on other cases); checks: stale: stated as established, where PLAN gives the place as the coordinator's default (beyond its support).
2. Such an error is reported once per call that made the type; expressions the value flows to add none. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
3. Of two nested calls at alike-printing static arguments, only the inner is reported; the program is still refused (R-776). — *the checker: well-formedness errors*; kind: **defect** (R-776); overlap: none found (searched "R-776"); checks: R-776 NEGATIVE-VERIFIED, agrees (scout).
4. A type ill-formed where written keeps its error at the declaration. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
5. A local variable's right-hand side is walked first, so the error is at the call, not a later use. — *the checker: well-formedness errors*; kind: **property**; overlap: none found; checks: sound (scout).
6. In the library, by reading, reporting at the call changes no error, and the distance holds no well-formedness error. — *the harness and the gate: distance and count*; kind: **property**; overlap: F-53 (distance 0); checks: sound (scout).
7. Source: `TypeWellFormedChecker.scala`, `check`, `error`, `outside`, `within`, `SLocalVarDecl`. — kind: **detail**; checks: file found (scout).
8. Gated by six `XXXStaticArgBound*` and `XXXIllFormedTypeAtDeclarationOnce` tests. — kind: **tests**; checks: found (scout).
9. Detail in `rung-checker-abstract-callsite` report, `SKEPTIC.md`, `JUDGE.md`. — kind: **pointer**.

- Shape: one subject (the checker: well-formedness errors).
- Title: claim 1; the body serves it. Stale finding: the place of the report is a default of the coordinator's, not stated.
~~~

### F-298
- The map's line: F-298 · rewritten in place: "the code generator: builtinPrimitive bodies and native wrappers" (owner) · defects: R-849, R-865, R-884 (6); R-882, R-883 (7) · check: a ledger row's status disagrees · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-native "the code generator: builtinPrimitive bodies and native wrappers", owner F-298 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 6, ledger rows 849, 865, 884.
- Defect: claim 7, ledger rows 882, 883.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O18, "Native wrappers": the generated wrapper over the box classes and ForeignJava; with F-106 (not in this chunk, chunk natives), F-301 (not in this chunk, chunk natives), F-309 (not in this chunk, chunk natives).
- Group of overlap O22, "Native bindings and their counts": the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values; with F-32 (not in this chunk, chunk natives), F-299 (not in this chunk, chunk natives), F-303 (not in this chunk, chunk natives), F-306 (not in this chunk, chunk natives), F-307 (not in this chunk, chunk natives), F-308 (not in this chunk, chunk natives), F-310 (not in this chunk, chunk natives), F-311 (not in this chunk, chunk natives), F-312 (not in this chunk, chunk natives), F-313 (not in this chunk, chunk integers), F-314 (not in this chunk, chunk natives), F-323 (not in this chunk, chunk natives), F-327 (not in this chunk, chunk natives), F-328 (not in this chunk, chunk natives), F-330 (not in this chunk, chunk natives), F-332 (not in this chunk, chunk natives), F-333 (not in this chunk, chunk natives), F-335 (not in this chunk, chunk runtime).
- Group of overlap O58, "The native helpers' typing": Java types read as the one library's; with F-308 (not in this chunk, chunk natives), F-322 (not in this chunk, chunk natives).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role mechanism, fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-298 "A `builtinPrimitive` body whose string names a static helper of `nativeHelpers/` compiles on the compiled path as a call of that helper"

1. A `builtinPrimitive` body naming a static helper of `nativeHelpers/` compiles as a call of that helper. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:107 (same), F-32 (glue classes); checks: sound (scout).
2. It builds P-58. — kind: **pointer**.
3. At the parse, in every run but walk's, the count and distance stages among them, the rewrite makes such a body a call through a synthetic `import java`, `self` first, checked against the helper's Java signature. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:107; checks: `BuiltinPrimitiveRewriter.java` found (scout).
4. In walk's world the checker reads the Java types as the one library's, `int` as `ZZ32`, as a written `import java` (F-180; R-845). — *the checker: native helper typing*; kind: **property**; overlap: F-322 ("reads a helper's Java types as the one library's (F-298)"), F-180 (R-845); checks: R-845 NEGATIVE-VERIFIED; `NamingCzarJUTest.testForeignOneLibrary` not searched (scout).
5. A string under the package that names no public static method is a static error. — *the code generator: builtinPrimitive rewrite*; kind: **property**; overlap: compiler.md:108-111; checks: sound (scout).
6. Every other body stays a `builtinPrimitive` call, typed at its return type, and a compile refuses it: outside the package, varargs (R-849), local functions and object expressions (R-865), components importing a grammar (R-884). — *the code generator: builtinPrimitive rewrite*; kind: **defect** (R-849, R-865, R-884); overlap: compiler.md:108-123 (same rows); checks: stale: R-849 is CONTESTED, given without a status word (status disagrees); 865, 884 NEGATIVE-VERIFIED (scout).
7. One static flag that the JVM's newest repository sets switches the rewrite, so `parse` and `api` rewrite only after a compile in the same JVM (R-882), and a component is parsed four times (R-883). — *the code generator: builtinPrimitive rewrite*; kind: **defect** (R-882, R-883); overlap: compiler.md:112 (R-882); checks: rows NEGATIVE-VERIFIED (scout).
8. F-308 gives the transfers and their limits (R-885, R-886); F-301 the bytes. — kind: **pointer**.
9. The skill's `compiler.md`, "Natives", gives the messages. — kind: **pointer**.
10. Tests: `NativeHelperBindingCompiled` and four refusal tests; `NamingCzarJUTest.testForeignOneLibrary`. — kind: **tests**; checks: found except the JUnit test, not searched (scout).
11. Detail in `rung-natives-compiled` report. — kind: **pointer**.

- Shape: several subjects (the code generator: builtinPrimitive rewrite; the checker: native helper typing), much of it in the skill.
- Title: claim 1; the body serves it, with its defects.
~~~

### F-417
- The map's line: F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-typecase "both paths: typecase and its bound names", owner F-382 (claims 1, 2, 3, 4, 5, 6).
- Defect: claim 3, ledger row 1164.
- Group of overlap O101, "Typecase tuple patterns": how each path binds a typecase clause's tuple pattern; with F-384 (not in this chunk, chunk sizes), F-382 (not in this chunk, chunk sizes).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role requirement, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role evidence, serves 1, fate stays
  - claim 6: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-417, "Under walk a typecase tuple pattern binds by position"

- Base: new since 2026-11-24.
- Now: F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · both paths: typecase and its bound names · Under walk, where a `typecase` clause's pattern is a tuple of two or more bindings and the value a tuple, each plain name binds its own element, as compiled (F-384), a type pattern binds no name and a nested pattern binds inside its element; elsewhere a single name takes the whole value. → stays
  - c2 · property · requirement of c1 · both paths: typecase and its bound names · So `(s: String, ZZ32) => s` gives the string and `(first, ZZ32) => first` gives `"s"` for `("s", 3)`. → stays
  - c3 · defect · condition of c1 · both paths: typecase and its bound names · Two `_` names in one pattern still stop, 'Redefinition of Var/value _' (R-1164). → stays; description to R-1164
  - c4 · detail · mechanism of c1 · both paths: typecase and its bound names · Source: `Evaluator.java`, `forTypecase`, `bindByPosition`, `bindNested`. → stays
  - c5 · tests · evidence of c1 · both paths: typecase and its bound names · Tests: `TypecaseTypeOnlyElementWalk.fss`, `TypecaseTupleArmMixedBinderWalk.fss`. → stays
  - c6 · pointer · evidence of c1 · both paths: typecase and its bound names · Detail in `rung-walk-evaluator-small-defects/REPORT.md`. → stays
- Overlap:
  - c1: F-384 (the compiled path binds a tuple pattern's names), F-382 (only an element of a tuple of names still binds). Searched "tuple pattern", `bindByPosition`, "tuple of names". c3: none found (searched "R-1164").
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a typecase tuple pattern binds by position (c1); the body serves it.
~~~

### F-146
- The map's line: F-146 · rewritten in place: "the checker: sizes" (owner F-67) · defects: R-683 (5); R-767 (6); R-675 (7) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: C-sizes "the checker: sizes", owner F-67 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 5, ledger row 683.
- Defect: claim 6, ledger row 767.
- Defect: claim 7, ledger row 675.
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (not in this chunk, chunk sizes), F-38 (not in this chunk, chunk sizes), F-50 (not in this chunk, chunk overloading), F-67 (not in this chunk, chunk sizes), F-68 (not in this chunk, chunk sizes), F-69 (not in this chunk, chunk sizes), F-176 (in this chunk).
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-176 (in this chunk), F-222 (not in this chunk, chunk sizes), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-176 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role condition, fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-1.md, word for word:

~~~
## F-146, "The compiled checker accepts arithmetic in a size"

- Claims:
  - c1 · property · the checker: size arithmetic · The compiled checker accepts arithmetic in a size.
  - c2 · pointer · · It builds P-55, the curator's decision on arithmetic in a size.
  - c3 · property · the checker: size arithmetic · Two sizes are the same where their written forms match once each operation on numerals is computed.
  - c4 · property · the checker: size arithmetic · They differ only as two different numerals or two different size parameters; any other pair is not known to differ.
  - c5 · defect · the checker: size arithmetic · So the checker calls a `typecase` clause unreachable that walk reaches at equal arguments (R-683, contested).
  - c6 · defect · walk: size arithmetic · Neither path infers a static parameter that a parameter type writes inside an operation (R-767).
  - c7 · defect · the compiled runtime: class loader size checks · The class loader can make a size outside its kind's range, where walk refuses it (R-675).
  - c8 · tests · the checker: size arithmetic · Gated by `compiler_tests/NatArith*`.
  - c9 · pointer · · Detail in `rung-size-expressions/REPORT.md` section 1 and 12.
- Overlap:
  - c1, c3, c4: F-176 ("two size arguments are identical when they are written alike once each operation ... Two sizes are known to differ when they are two different numerals"), the skill (revival-changes.md:83). Searched `P-55`, `written form`, `known to differ`.
  - c5: none found (searched `row 683`).
  - c6: F-176 (R-767, `IntNat.unifyStaticArg`). Searched `row 767`.
  - c7: F-140, F-222 (R-675). Searched `row 675`.
- Checks: no finding. Scout: tests found; R-675, R-767 agree, 683 CONTESTED agrees; "Item 15, 15a with its part (b)" is bold text at line 16 inside section 1, not a heading.
- Shape: one subject (the checker: size arithmetic), with c6 and c7 from other subjects. Title: the checker accepts size arithmetic and compares by written form; the body serves it.
~~~

### F-176
- The map's line: F-176 · rewritten in place: "the specification: sizes" (owner) · defects: R-767 (9) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: S-sizes "the specification: sizes", owner F-176 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 9, ledger row 767.
- Group of overlap O25, "Sizes in the checker": nat and int parameters checked, 'Could not infer static argument', R-400; with F-20 (not in this chunk, chunk sizes), F-38 (not in this chunk, chunk sizes), F-50 (not in this chunk, chunk overloading), F-67 (not in this chunk, chunk sizes), F-68 (not in this chunk, chunk sizes), F-69 (not in this chunk, chunk sizes), F-146 (in this chunk).
- Group of overlap O26, "Sizes as values and out of range": a size's range and its arithmetic (R-962, R-675, R-767); with F-74 (not in this chunk, chunk numerals), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (in this chunk), F-222 (not in this chunk, chunk sizes), F-342 (not in this chunk, chunk numerals).
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (in this chunk), F-181 (not in this chunk, chunk classes), F-222 (not in this chunk, chunk sizes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: fate stays
  - claim 9: role condition, fate stays
  - claim 10: role evidence, fate stays
- Its claims, from claims-spec.md, word for word:

~~~
## F-176 "The specification allows arithmetic in a size"

Claims:
1. The specification allows arithmetic in a size — the specification: sizes — property
2. Two size arguments are identical when written alike once each operation whose operands are numerals is replaced by its value — the specification: sizes — property
3. It states P-55 — the specification: sizes — pointer
4. By the grammar, a size is a numeral, a name, a sum, a difference, a product, a power to a numeral or a name, or a bracketed size — the specification: sizes — property
5. So `2 3` and `6` are identical, but `s0 s1` and `s1 s0` are not — the specification: sizes — property
6. Two types are identical when they have the same name and identical static arguments, sizes compared this way — the specification: sizes — property
7. Two sizes are known to differ when they are two different numerals; a static parameter, or a size holding one, is not known to differ from a numeral — the specification: sizes — property
8. F-146 gives the compiled checker, and F-222 walk's arithmetic — the specification: sizes — pointer
9. When walk infers a size parameter from a call's argument type, it matches a numeral and binds a name, and solves no size written as an operation, read in `IntNat.unifyStaticArg` and observed in R-767 — walk: size inference — defect (R-767)
10. Source: `types-vals-vars.tex:49-62` and the grammar's `IntExpr` — the specification: sizes — detail

Overlap:
- 1, 2, 5: F-146 ("The compiled checker accepts arithmetic in a size, and compares two sizes by their written form once it has computed …"); F-67 ("so `2 3` equals `6` but `m n` does not equal `n m` (F-146)"). Searched [arithmetic in a size], [sizes identical], [2 3]. Skill: `revival-changes.md:83`.
- 4, 6, 7: none found. Searched [known to differ], [IntExpr].
- 9: F-146 ("a parameter that a parameter type writes inside an operation (R-767)"). Searched [R-767], [unifyStaticArg].

Checks: sound as checked; the scout notes `unifyStaticArg` at `IntNat.java:127`, ending near `:146`, where the entry cites `:126-147`; R-767 NEGATIVE-VERIFIED agrees. The entry names no report; the history names Appendix I's entry as its source.

Shape: one subject (the specification: sizes), with walk's gap.
Title: arithmetic in a size and identity by written form; the body serves it.
~~~

