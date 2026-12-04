<!-- The plan of the re-sort's chunk "classes" (30 entries of FACTS) for the night of 2026-12-04, from the sorting map of 2026-12-02: its receivers and givers outside the chunk by hand, under the night's rule that a part crossing chunks is written only by the chunk that holds its receiver, then the map's lines for each entry by map-lines.py; the clarity workflow's re-sort mode reads it (tools/record-clarity/resort.md). -->

# The plan of the chunk "classes"

The chunk is the sorting map's "The code generator's classes and the shared syntax" (`explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6), 30 entries, fourth in the map's order of application. Tonight the chunks run side by side, so no other chunk's run has written a part into this chunk or into its receivers, and none will: each part that crosses chunks is written once, by the chunk that holds the receiver (`explorations/coordinator/overnight-2026-12-04/briefs/P01-chunk-plans.md`, "The problem"). This rule replaces `resort.md`'s "Entries outside the chunk" for a receiver: the writer writes no entry outside the chunk.

Since the map's base, `274357bd3`, a word diff of each entry's line finds that F-88, F-233, F-267, F-338, F-387, F-389, F-406, F-409 and F-414 did not change, and that the others changed only in their row citations, written `R-N` now, but for three, where the ledger split a row (one defect per row) and the entry now names the new rows:

- F-320: R-304 is now R-304 (a local function with static parameters of its own), R-1203 (two local functions of one name in a block) and R-1204 (one with the `atomic` modifier), by `42eef9876`; the entry cites "(R-304, R-1203, R-1204)" where the map's claim 3 has R-304.
- F-325: R-818 is now R-818 (an assumption at some dispatched arguments of a functional or dotted method), R-1216 (where a generic declaration below can take the call) and R-1217 (at a generic method's receiver or an overloaded generic function), by `473af17db`, which also made R-1218 and R-1219, not named here; the entry reads "R-818, R-1216 and R-1217 name their reproducers" where the map's claims 6 and 7 have R-818.
- F-400: R-1106 is now R-1106 (an `override` whose types name a static parameter of a generic trait or object) and R-1230 (an override of or by a method with static parameters of its own), by `ee309cb94`; the entry cites "(R-1106, R-1230)" where the map's claim 5 has R-1106.

Their claims hold as the map gives them; read each such claim's rows from the entry, not from the map's line. The giver F-352 and the receivers F-182, F-225 and F-34 changed only in row citations; F-100, F-117 and F-419 did not change.

## Receivers: entries outside the chunk that take a claim from it

Do not write these entries, and keep the claims named below in the giver, in its new line, as they stand; the applier cuts them from the giver once the receiver's chunk has landed, with the repoints of that cut. In `proposals.md`, give each such claim's place as "stays in F-N until the chunk X lands, then F-M". Where the map gives the claim's tests or pointer as copied, the giver keeps them in any case. The map marks three of these parts "against the order" (section 6); tonight that changes nothing, since no part is written by its giver.

- F-182, the owner of "the checker: declarations that neither path builds" (chunk harness), takes F-416's claims 1 and 2: "The front end accepts a `dim` without its `default` clause: `dim Length` gives the declaration no default unit", with its condition, "the compiled checker refuses any `dim` (R-26)". It copies claim 9's test of it, `tests/DimWithoutDefaultWalk.fss`, and claim 10's pointer, `compile-ladder/rung-front-end-build/REPORT.md`, "What changed and why, row by row". F-182 does not state it today. The map's section 8 leaves open whether a `dim` belongs with F-182's declarations (below).
- F-419, the owner of "walk: refusals at load of ill-formed declarations" (chunk overloading), takes F-416's claim 7: "Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.'" It copies claim 9's test, `tests/UndeclaredChainOperatorWalk.fss`, and claim 10's pointer. Against the order. F-419 does not state it today. F-403 (chunk integers) points to F-416 for this claim ("is refused at load under walk (F-416)"); that pointer is repointed to F-419 with the cut.
- F-100, the owner of "the tools: the build and the caches" (chunk harness), takes F-416's claim 8: "`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one." It copies claim 9's test, `syntax_abstractions/rats/RatsTempDirJUTest.java`, and claim 10's pointer. F-100 does not state it today.
- F-225, the owner of "the checker: self types and intersections" (chunk comprises), takes F-406's claim 7: "A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408)." F-225 already gives the reading that it rests on ("In a trait whose `comprises` clause lists types ... the signatures keep `self` at the plain trait type"); the narrower return type that checks is new to it. F-406's tests (claim 8) include `FunctionalMethodComprisedObject` and `ComprisesSelfAbstractFunctionalMethodCall`; the map copies none of them.
- F-117, the subject "the compiled runtime: the cells of mutable variables and var fields" (owner F-374, chunk runtime), takes F-414's claim 3: "The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back." It copies claim 4's test, `compiler_tests/TupleLocalVarCompiled`, and claim 5's pointer, `compile-ladder/rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why". Against the order. F-117 gives the cell's type for an arrow-typed variable and does not name a tuple today. Once the cut is made, F-414 keeps claims 1 and 2, the repeated name in an `extends` clause, with claims 4 and 5.
- F-34, the owner of "the code generator: what it refuses against the one library" (chunk runtime), takes F-181's claim 8: "An array comprehension has no case either" (the code generator's), whose row the map gives as R-50. Against the order. The map's section 8 leaves open whether R-50, which holds array comprehensions under walk, covers the compiled path (below); the assessor settles that before the claim's place is written, and F-181 keeps the claim tonight as it stands in the entry ("an array comprehension has no case either"). F-34 does not state it today.

The claim numbers are the map's (`map.json`, `cross_chunk_parts`); the claims blocks below give each claim's words, and the entry's own text is the source.

## Givers: entries outside the chunk that send a claim to it

Add each claim to the taking entry from the giver's text below (the giver's line at the base, unchanged since but for row citations); the giver keeps it until its own chunk lands, and its applier cuts it then.

- F-352 (chunk runtime, merged there into F-396) sends its claim 8, subject "the code generator: the classes of traits and objects", to F-372: "The trait table's search by the prelude's api names stays, and no compiled test reaches it (F-391)." In F-352's text: "the trait table's search by the prelude's api names (R-942, fixed since; the search stays, and no compiled test reaches it, F-391)". R-942, the wall that the search met, is F-352's history (claims 6 and 7), not this claim. F-391, in this chunk and of the same subject, already states the second half as its claim 6 ("no compiled test reaches the trait table's search by the prelude's names", which stays in F-391 by the map); so the half that is new is that the search stays after R-942's fix. Give the claim one home, as the goal's "each thing has one home" asks: the map's receiver is F-372, and the writer who finds F-391 the better home for it, beside its own claim 6, says so in `proposals.md` with the reason.

## Points of the map's section 8 for this chunk

The assessor settles each by a bounded read before the writer rewords the claim (`MAP.md`, section 8; `resort.md`, "The assessor's part"):

- F-39: whether nine test files declare an `opr` parameter (15 by a loose grep, 2 by a strict one).
- F-267: whether the checker still refuses the subtrait; there is no row, no test, and the probes are gone.
- F-320, claim 5: a `test` method compiled once in a probe, and F-34's measure on `dbf4825e0`, were not run again.
- F-391's `CodeGen.hasBodyInItsTrait` and F-393's rehearsal patch were not checked by the scout.
- F-409, claim 6: names no ledger row; the map sends it to a new row (section 5, "no row named").
- Rows that no other entry names: F-181, claims 2, 6, 8 and 13; F-325, claims 6 to 8; F-368, claims 6 to 9; F-392, claim 3; F-394, claims 5 and 7. The map sends each description to its row and leaves the row's number in the entry.
- F-363, claim 9 (a selector after a superscript): no row; check the specification and the team's design before calling it a defect.
- F-416, claims 1 and 2: whether a `dim` declaration belongs with F-182's declarations that neither path builds; walk accepts one without its `default` clause, and the compiled checker refuses any (R-26). The claims stay in F-416 tonight in any case (above).
- F-181, claim 8: an array comprehension has no case in the code generator; R-50 holds array comprehensions under walk. Whether R-50 covers the compiled path is open.
- The claims of F-362, F-372, F-378, F-387, F-389, F-400 and F-406 (claims file `claims-landed-3.md`): no source read their behavioural claims against the tree on 2026-11-24; "sound as checked" means only that the cited items exist. F-181's claims block is from the refresh's `evidence/claims-spec.md`, but on 2026-11-24 it was in `claims-arrays.md`, so that point does not reach it.
- For information, not this chunk's to settle: F-54 (chunk export) may point to F-233 without support, as F-53 does; F-233 stays as the map gives it.

## The entries

F-22, F-23, F-39, F-88, F-226, F-233, F-267, F-320, F-325, F-338, F-391, F-392, F-393, F-394, F-409, F-362, F-363, F-369, F-372, F-378, F-387, F-389, F-398, F-399, F-400, F-406, F-414, F-416, F-368, F-181.


## The sorting map's lines for these entries

Data from the sorting map, ../../sorting-map-2026-12-02/map.json (MAP.md beside it, sections 3 to 5), and the claims files beside it. For each entry: the map's line, which gives its disposition; the subjects of its claims, each with the entry that owns it; where each part goes; its claims as the claims file numbers them. Each other entry is marked as in this chunk or not.

### F-22
- The map's line: F-22 · rewritten in place: "both paths: an api and a component of another name" (owner) · cut: detail 4; plan 7 · defects: R-320 (1); R-320 (5) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: B-link "both paths: an api and a component of another name", owner F-22 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: detail 4; plan 7.
- Defect: claim 1, ledger row 320.
- Defect: claim 5, ledger row 320.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role mechanism, fate cut
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role history, fate cut
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-22, "When a component's name differs from the api that it exports, neither path finds the component ..."

1. Claims
   - C1. When a component's name differs from its exported api, neither path finds it, for a function or variable alike. Subject: both paths: api-to-component linking. Kind: defect (R-320).
   - C2. The specification resolves an imported api to any component that exports it. Subject: the specification: components. Kind: property.
   - C3. The tree looks only under the api's name unless a user maps it with `LinkShell`'s `alink` or `clink`. Subject: both paths: api-to-component linking. Kind: property.
   - C4. `Linker.whoIsImplementingMyAPI` looks this way, so `fortress link` and walk print "Could not find an implementation". Subject: both paths: api-to-component linking. Kind: detail.
   - C5. The code generator names a reference after the api and the class after the component; without `fortress link`, files compiled one by one die with `NoClassDefFoundError`. Subject: the code generator: api-named references. Kind: defect (R-320).
   - C6. The missing step is the repository's search for the component. Subject: both paths: api-to-component linking. Kind: property.
   - C7. The report names two repairs, neither built: a source-path search, or api-named forwarders. Subject: both paths: api-to-component linking. Kind: plan.
   - C8. Workaround: name the api after its component. Kind: property.
   - C9. Gated by `XXXExportVarRungXLinked.test`. Kind: tests.
2. Overlaps: C1, C3-C6: none in FACTS (searched "whoIsImplementingMyAPI", "R-320", "alink", "Could not find an implementation"); skill compiler.md:166 (scout). C5: F-181 shares `NoClassDefFoundError` only.
3. Checks: sound (scout: R-320 NEGATIVE-VERIFIED agrees; test found).
4. Shape: mostly a defect (R-320). Title: neither path finds a differently named component; the body serves it.
~~~

### F-23
- The map's line: F-23 · rewritten in place: "both paths: source spans of comments" (owner) · defects: R-359 (1) · refreshed.
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: B-spans "both paths: source spans of comments", owner F-23 (claims 1, 2, 3).
- Defect: claim 1, ledger row 359.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: fate stays
- Its claims, from claims-exec.md, word for word:

~~~
### F-23, "A comment placed after a declaration that ends in an expression or a type becomes part of that declaration's source span ..."

1. Claims
   - C1. A comment after a declaration that ends in an expression or a type joins its source span and its unambiguous name. Subject: both paths: parser source spans. Kind: defect (R-359).
   - C2. `createSpan` trims back over spaces only; a declaration ending in `end` is unaffected. Subject: both paths: parser source spans. Kind: detail.
   - C3. So a comment-only library edit can change the syntax tree, and a before-and-after comparison maps positions first. Subject: both paths: parser source spans. Kind: property.
2. Overlaps: C1: F-389 [class named by "source span", other subject]; skill library.md:62 (scout). Searched "createSpan", "R-359": only F-23.
3. Checks: sound (scout: R-359 NEGATIVE-BOUNDED agrees).
4. Shape: one subject (both paths: parser source spans), mostly a defect. Title matches; the body serves it.
~~~

### F-39
- The map's line: F-39 · rewritten in place: "both paths: operator static parameters" (owner) · defects: R-1157 (9) · check: cites a thing that is gone, unsettled, to investigate · check: see its claims file · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-opr "both paths: operator static parameters", owner F-39 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 9, ledger row 1157.
- Today's checks: cites a thing that is gone or moved; settled at the base: the skeptic's probe that was gone is no longer cited. Open: "nine test files declare one" (c4) was not reproduced (a loose grep gives 15, a strict one 2), so a writer counts them before c4 stays.; unsettled, to investigate.
- Group of overlap O55, "Operator static arguments": an opr static parameter; with F-267 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role condition, serves 3, fate stays
  - claim 5: fate gone
  - claim 6: fate gone
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-39, "An operator static argument is a name substituted when the declaration is instantiated ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-1.md): F-39 · rewritten in place: "both paths: operator static parameters" (owner) · out: plan 6; detail 4 · defects: R-366 (5) · check: cites a thing that is gone, unsettled.
- Now: F-39 · rewritten in place: "both paths: operator static parameters" (owner) · defects: R-1157 (9) · check: cites a thing that is gone, unsettled, to investigate · check: see its claims file · refreshed.
- Claims:
  - c1 · property · claim · both paths: operator static parameters · An `opr` static argument is a name substituted at instantiation, by the specification and on both paths; no code reads it at run time. → stays
  - c2 · property · mechanism of c1 · both paths: operator static parameters · The compiled path carries it in the instantiation's class name; it has no descriptor. → stays
  - c3 · property · claim · both paths: operator static parameters · No live declaration of the one library has an `opr` parameter; `embiggen`'s and `Monoid`'s are in comments. → stays
  - c4 · detail · condition of c3 · both paths: operator static parameters · Nine test files in three test folders declare one. → stays
  - c5 · defect · gone at the base · both paths: operator static parameters · Compiled, `Op[\+\]()` dies with `NoSuchMethodError` on the descriptor's factory, where walk prints it (R-366, `XXXOprParamRungS`).
  - c6 · plan · gone at the base · both paths: operator static parameters · A three-line `MethodInstantiater` change, not landed, fixes R-366's probe program; the gated test was not run with it.
  - c7 · property · condition of c1 · both paths: operator static parameters · An operator static parameter is declared `opr`, as in `object Op[\opr ODOT\]() end`, and walk and the specification substitute its name into the declaring type's methods. → stays
  - c8 · property · claim · both paths: operator static parameters · Compiled, `Op[\+\]()` prints `Op[\+\]` as walk does: where no static argument is left after the `opr` ones, `MethodInstantiater.rttiReference` reads the RTTI class's singleton (`OprParamOnlyObjectCompiled`). → stays
  - c9 · defect · condition of c1 · both paths: operator static parameters · Walk dies on an object whose `opr` names its own operator method, which the compiled path runs (R-1157, `XXXOprParamMethodWalk`). → stays; description to R-1157
  - c10 · pointer · evidence of c1 · both paths: operator static parameters · Detail in `perf-probes/nat/opr-kind-history.md` sections 2 and 3. → stays
- Overlap:
  - c8: none found (searched `rttiReference`, `OprParamOnly`). c9: none found (searched "R-1157", `XXXOprParamMethod`).
- Checks: cites a thing that is gone or moved; unsettled, to investigate; settled at the base: the skeptic's probe that was gone is no longer cited. Open: "nine test files declare one" (c4) was not reproduced (a loose grep gives 15, a strict one 2), so a writer counts them before c4 stays.
- Shape: one subject. Title: an opr static argument is a name substituted at instantiation (c1); the body serves it.
- Note: c5 (R-366) and c6 (its fix, then a plan) are gone at the base: R-366 is FIXED and c8 states the fixed behaviour.
~~~

### F-88
- The map's line: F-88 · stays as it is: "the checker: inheritance, override and getters" (owner).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-inherit "the checker: inheritance, override and getters", owner F-88 (claims 1, 2, 3, 5); G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 4).
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-147 (not in this chunk, chunk overloading), F-315 (not in this chunk, chunk sizes), F-394 (in this chunk), F-400 (in this chunk).
- Group of overlap O43, "The Meet Rule and cover at load": the cover search on both paths; with F-7 (not in this chunk, chunk harness), F-27 (not in this chunk, chunk overloading), F-80 (not in this chunk, chunk overloading), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-245 (not in this chunk, chunk overloading).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-325 (in this chunk), F-354 (not in this chunk, chunk export), F-372 (in this chunk), F-399 (in this chunk), F-400 (in this chunk), F-409 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
- Its claims, from claims-checker-2.md, word for word:

~~~
## F-88 "The compiled checker reads what a trait or object provides by the traits chapter's inheritance"

Claims:
1. The checker reads what a type provides by the traits chapter's inheritance: its own methods and its immediate supertypes', less those overridden or repeated. *the checker: inheritance and override* | property
2. It checks an overriding declaration's return type against the one it overrides. *the checker: inheritance and override* | property
3. So an object below a trait that redeclares an inherited method abstract must define it. *the checker: inheritance and override* | property
4. The code generator compiles `override` by the same reading (F-400). *the code generator: override* | pointer
5. `Override*`. *the checker: inheritance and override* | tests

Overlap:
- 1: F-142 (walk: what a type provides), F-80. Searched "provides".
- 2: F-394 (getter return type against the getter it keeps from inheritance), F-400, F-147 (walk). Searched "Override*", "override".

Checks: tests found (S2). No SC finding.

Shape: one subject (the checker: inheritance and override). Title: provision and override check; the body serves it.
~~~

### F-226
- The map's line: F-226 · stays as it is: "the checker: inheritance, override and getters" (owner F-88).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: C-inherit "the checker: inheritance, override and getters", owner F-88 (claims 1, 2, 3, 4, 5).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-226 "The compiled checker renames an inherited method's own static parameters apart"

1. The checker renames an inherited method's own static parameters apart from the inheriting type's in the overloading check, so `Generator.generate[\R\]` keeps its `R` (R-561). — *the checker: inherited static parameters*; kind: **property**; overlap: F-87 ("F-226 gives how it renames ..."); checks: R-561 FIXED (scout).
2. At a call, `commonInheritedMethods` instantiates each inherited method at its declaring trait's static arguments, first renaming clashing own parameters to `name$i`, which messages print (R-627). — *the checker: inherited static parameters*; kind: **property**; overlap: none found (searched `commonInheritedMethods`, "R-627"); checks: R-627 FIXED, `STypesUtil.scala` found (scout).
3. The same function builds the methods a trait's body sees, so a bare-name call inside a trait gets the same renaming. — *the checker: inherited static parameters*; kind: **property**; overlap: none found; checks: sound (scout).
4. Gated by `InheritedMethodStaticParamSameName`, `InheritedMethodByNameStaticParamSameName`, `MethodStaticArgReceiverSameName`. — kind: **tests**; checks: found (scout).
5. Detail in two rung reports. — kind: **pointer**.

- Shape: one subject (the checker: inherited static parameters).
- Title: claims 1 and 2; the body serves it.
~~~

### F-233
- The map's line: F-233 · stays as it is: "the code generator: local functions" (owner F-320).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-local "the code generator: local functions", owner F-320 (claims 1, 2, 3, 4).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role evidence, fate stays
  - claim 4: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-233 "The compiled checker types a block's local functions with their group in scope"

1. The checker types a block's local functions with their group in scope, so a sibling call from a function with no written return type checks. — *the checker: local functions*; kind: **property**; overlap: F-231 ("the repair that lets the checker check a block's local functions (R-680; F-233)"), F-53 ("nothing crashes (F-233)"); checks: R-680 FIXED (scout).
2. One that calls itself without a return type is refused for its reference cycle, as at top level. — *the checker: local functions*; kind: **property**; overlap: none found (searched "reference cycle"); checks: sound (scout).
3. Gated by `LocalFunctionSiblingInLoop`, `LocalFunctionSiblingCall`, `XXXLocalFunctionRecursiveUntypedReturn`. — kind: **tests**; checks: found (scout).
4. Detail in `rung-checker-bounds/REPORT.md` section 6. — kind: **pointer**.

- Shape: one subject (the checker: local functions).
- Title: claim 1; the body serves it.
~~~

### F-267
- The map's line: F-267 · rewritten in place: "the checker: inheritance, override and getters" (owner F-88) · defects: no row named (1) · check: unsettled, to investigate, cites a thing that is gone · refreshed (was split).
- Shape: mostly a defect. Disposition: rewritten.
- Subjects of its claims: C-inherit "the checker: inheritance, override and getters", owner F-88 (claims 1, 2, 3, 4, 5).
- Defect: claim 1, ledger row .
- Today's checks: cites a thing that is gone or moved; unsettled, to investigate.
- Group of overlap O55, "Operator static arguments": an opr static parameter; with F-39 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-3.md, word for word:

~~~
## F-267 "The compiled checker refuses a subtrait that inherits an abstract method named by an operator static argument"

1. The checker refuses a subtrait that inherits an abstract method named by an operator static argument, even at one instantiation. — *the checker: abstract-method check*; kind: **defect** (no row); overlap: F-39 ("An operator static argument is a name substituted when the declaration is instantiated, on both paths and by the specification"); checks: stale: does it still refuse? no row or test holds it (unsettled).
2. The specification and walk substitute the name. — *the specification: operator static arguments*; kind: **property**; overlap: F-39 (same); checks: none.
3. The abstract-method check matches by name and does not first put in the operator argument (`AbstractMethodChecker.scala:100-101`, by reading). — *the checker: abstract-method check*; kind: **detail**; checks: lines found (scout).
4. Observed in probes `OprSingle` and `OprInstancesOplus`; no row or test holds it. — kind: **history**; checks: stale: the probes are not in `git ls-files` (cites a thing that is gone).
5. Detail in `spec-refused-examples-judgement.md` section 4. — kind: **pointer**.

- Shape: mostly a defect, with no ledger row.
- Title: claim 1; the body serves it.
~~~

### F-320
- The map's line: F-320 · rewritten in place: "the code generator: local functions" (owner) · defects: R-304 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-local "the code generator: local functions", owner F-320 (claims 1, 2, 3, 4, 5, 6, 7).
- Defect: claim 3, ledger row 304.
- Group of overlap O41, "Varargs": ImmutableArray[\T, ZZ32\] on both sides (R-624); with F-86 (not in this chunk, chunk runtime), F-315 (not in this chunk, chunk sizes), F-352 (not in this chunk, chunk runtime), F-390 (not in this chunk, chunk runtime).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (not in this chunk, chunk comprises), F-181 (in this chunk), F-244 (not in this chunk, chunk comprises), F-250 (not in this chunk, chunk comprises), F-251 (not in this chunk, chunk comprises), F-255 (not in this chunk, chunk comprises), F-256 (not in this chunk, chunk comprises), F-281 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: role evidence, fate stays
  - claim 7: fate stays
- Its claims, from claims-checker-4.md, word for word:

~~~
## F-320 "The code generator compiles a block's local functions as closures"

1. The code generator compiles a block's local functions as closures, recursive and mutually recursive without a mutable cell. — *the code generator: local functions*; kind: **property**; overlap: compiler.md:55-58 (same); checks: sound (scout).
2. Each is a closure class bound under its name; it reaches itself as `this` and siblings through fields the block sets once before the body runs. — *the code generator: local functions*; kind: **property**; overlap: compiler.md:55-58; checks: sound (scout).
3. It refuses, after the checker passes, local functions with own static parameters, two of one name, and `atomic` (R-304). — *the code generator: local functions*; kind: **defect** (R-304); overlap: compiler.md:55-58; none in FACTS (searched "R-304"); checks: R-304 NEGATIVE-VERIFIED (scout).
4. A varargs one stops against the prelude and compiles under the one library (F-390). — *the code generator: local functions*; kind: **property**; overlap: F-390 (varargs under the one library); checks: sound (scout).
5. By F-34's measure on `dbf4825e0`'s code, once, all nine library declarations that stopped at 'Can't compile LetFn' emit. — *the code generator: library declarations*; kind: **history**; checks: not re-run (scout).
6. Gated by five tests, their walk guards and three refusal tests. — kind: **tests**; checks: found (scout).
7. Detail in `rung-codegen-local-functions` report. — kind: **pointer**.

- Shape: one subject (the code generator: local functions).
- Title: claim 1; the body serves it.
~~~

### F-325
- The map's line: F-325 · rewritten in place: "both paths: type assumptions" (owner) · defects: R-818 (6); R-818 (7); R-919, R-922 (8) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-asif "both paths: type assumptions", owner F-325 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- Defect: claim 6, ledger row 818.
- Defect: claim 7, ledger row 818.
- Defect: claim 8, ledger rows 919, 922.
- Group of overlap O65, "Type assumptions": asif at a receiver and an argument; with F-34 (not in this chunk, chunk runtime), F-379 (not in this chunk, chunk integers), F-391 (in this chunk).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (in this chunk), F-354 (not in this chunk, chunk export), F-372 (in this chunk), F-399 (in this chunk), F-400 (in this chunk), F-409 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role claim, fate stays
  - claim 4: role mechanism, serves 3, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role condition, serves 3, fate stays
  - claim 7: role condition, serves 3, fate stays
  - claim 8: role claim, fate stays
  - claim 9: role claim, fate stays
  - claim 10: role mechanism, serves 1, 2, 3, fate stays
  - claim 11: role evidence, serves 1, 2, 3, 8, 9, fate stays
  - claim 12: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-checker.md, word for word:

~~~
## F-325, "The code generator compiles a type assumption at a method call's receiver, at a call ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-checker-5.md): F-325 · rewritten in place: "both paths: type assumptions" (owner) · out: detail 4, 10 · defects: R-818 (6, 7); R-919, R-920, R-922 (8).
- Now: F-325 · rewritten in place: "both paths: type assumptions" (owner) · defects: R-818 (6); R-818 (7); R-919, R-922 (8) · refreshed.
- Claims:
  - c1 · property · claim · both paths: type assumptions · At a receiver, `(e asif T).m(args)` calls the body that `T` gives `m` as a static method, `self` first. → stays
  - c2 · property · claim · both paths: type assumptions · Where every dispatched argument is an assumption, the call runs the declaration that the checker resolves, without dispatch. → stays
  - c3 · property · claim · both paths: type assumptions · Where only some are, a call of an overloaded function or operator of its own component dispatches among the reachable declarations at or below the resolved one, on the other arguments' run-time types, as walk does. → stays
  - c4 · detail · mechanism of c3 · both paths: type assumptions · Such a call takes a direct call, the resolved dispatch method, or a dispatch method of its own in a class `<component>$asif@<span>`. → stays
  - c5 · property · claim · both paths: type assumptions · Elsewhere an assumption is the value at `T`. → stays
  - c6 · defect · condition of c3 · both paths: type assumptions · The partial calls of a functional method, of an overloaded method on an assumed receiver, a dotted call with an assumed argument, and one whose dispatch would hold a functional method are refused (R-818). → stays; description to R-818
  - c7 · defect · condition of c3 · both paths: type assumptions · A generic declaration at or below the resolved one, a generic method on an assumed receiver and an overloaded generic function are refused with messages of their own (R-818). → stays; description to R-818
  - c8 · defect · claim · both paths: type assumptions · Under walk an assumption stays on a bound value (R-919), a binding takes a tuple under one apart into its plain elements, and a generic method on an assumed receiver stops (R-922). → stays; description to R-919, R-922
  - c9 · property · claim · both paths: type assumptions · Under walk an overloaded method on an assumed receiver runs. → stays
  - c10 · detail · mechanism of c1, c2, c3 · both paths: type assumptions · The source methods are `forAsIfExpr`, `assumedReceiverCall`, `assumedArgumentsCall`, `partiallyAssumedCall`, `membersUnderAssumptions`, `generateDispatchAmong`. → stays
  - c11 · tests · evidence of c1, c2, c3, c8, c9 · both paths: type assumptions · `AsIfCallsCompiled`, `AsIfPartialCallCompiled`, `AsIfPartialDispatchCompiled`, `AsIfCallsWalk`, `AsIfOverloadedMethodWalk`. → stays
  - c12 · pointer · evidence of c1 · both paths: type assumptions · Detail in `rung-partial-assumption/REPORT.md` and `rung-codegen-asif/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-checker-5.md`, F-325; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: where the code generator compiles a type assumption and which partial calls stay refused (c1 to c7); the body serves it, with walk's side.
- Note: c4 and c10 are the route and the classes a worker searches for, so they stay; the refused forms and messages of c6 and c7 go to R-818, the verdict stays.
~~~

### F-338
- The map's line: F-338 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: history 3 · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5).
- Claims to move out of the entry, by kind: history 3.
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-352 (not in this chunk, chunk runtime), F-372 (in this chunk), F-391 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role mechanism, fate stays
  - claim 3: role history, fate cut
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-338, "The code generator compiles an object or trait whose first supertrait is an imported api's trait ..."

- Claims:
  1. [property] {the code generator: trait table} The code generator compiles an object or trait whose first supertrait is an imported api's trait, also with a same-named method from a later supertrait.
  2. [detail] {the code generator: trait table} `dumpMethodChaining` reads the first supertrait's methods through `CodeGen.firstSupertraitMethods`, naming each declaration's trait as the extends clause writes it.
  3. [history] {the code generator: trait table} `STypesUtil.allMethods` already gives them that name (F-391), so the renaming changes no entry.
  4. [tests] {the code generator: trait table} `TraitTableApiTraitCompiled`.
  5. [pointer] Detail in `rung-codegen-trait-table/REPORT.md`.
- Overlaps:
  - 1: F-391 (title: "a method of an imported api's trait is found by its api" [imported api]); F-372 ("forwards to a body that an imported api's trait holds" [imported api]).
- Checks: test found (scout 4). No stale finding.
- Shape: one subject (the code generator: trait table).
- Title: states the compile; claim 3 says the change is now redundant with F-391.
~~~

### F-391
- The map's line: F-391 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "both paths: type assumptions" (4, 5) to F-325 · defects: R-1088 (5) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 6, 7, 8); B-asif "both paths: type assumptions", owner F-325 (claims 4, 5).
- A part goes to another entry: claims 4, 5, subject "both paths: type assumptions", owner F-325, to F-325 (in this chunk).
- Defect: claim 5, ledger row 1088.
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-338 (in this chunk), F-352 (not in this chunk, chunk runtime), F-372 (in this chunk).
- Group of overlap O65, "Type assumptions": asif at a receiver and an argument; with F-34 (not in this chunk, chunk runtime), F-325 (in this chunk), F-379 (not in this chunk, chunk integers).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: role claim, fate move F-325
  - claim 5: role claim, fate move F-325
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-391, "The code generator gathers a trait's methods with entries that name each trait as the trait table finds it ..."

- Claims:
  1. [property] {the code generator: trait table} `STypesUtil.gatherMethods` names the trait of a type's own declarations by the name the table was asked for.
  2. [property] {the code generator: trait table} A functional method's special arrow names its trait with the api of its self type (`nameBySelfType`).
  3. [property] {the code generator: trait table} So an object's overload beside a method inherited from an api's trait, a call at an assumption of such a trait and the one library's `Array1` compile.
  4. [property] {the code generator: type assumptions} A call at an assumption runs the trait's body, also over an object's override (`hasBodyInItsTrait`).
  5. [defect] {the code generator: type assumptions} Except a method of a generic trait whose parameter has the trait's type parameter, where the code generator stops (R-1088).
  6. [property] {the code generator: trait table} No compiled test reaches the trait table's search by the prelude's names.
  7. [tests] {the code generator: trait table} Five `compiler_tests` and `OneLibraryArray1.test`.
  8. [pointer] Detail in `rung-api-method-index/REPORT.md`.
- Overlaps:
  - 1-3: F-338 (title: an imported api's trait as first supertrait [imported api]); F-372 (forwards to a body of an imported api's trait).
  - 4: F-325 (claims 1-3, the assumption forms) [assumption].
  - 5: none found [R-1088].
  - 6: F-352 ("the search stays, and no compiled test reaches it, F-391") [trait table].
- Checks: all found; `hasBodyInItsTrait` not grepped; R-1088 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: several subjects: the code generator: trait table; the code generator: type assumptions.
- Title: states the naming and that no test reaches the prelude-name search; the body serves it, with assumption claims (4-5) on F-325's subject.
~~~

### F-392
- The map's line: F-392 · rewritten in place: "the code generator: generic methods on a type-variable receiver" (owner) · defects: R-1093 (3) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-tvrecv "the code generator: generic methods on a type-variable receiver", owner F-392 (claims 1, 2, 3, 4, 5).
- Defect: claim 3, ledger row 1093.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: role evidence, fate stays
  - claim 5: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-392, "The code generator compiles a generic method called on a receiver typed by a type variable."

- Claims:
  1. [property] {the code generator: type-variable receivers} The code generator casts the receiver to the variable's bound that declares or inherits the method, the most specific where several do, and the receiver object's own method runs.
  2. [property] {the code generator: type-variable receivers} The bounds include a `where` clause's, also that of a calling method with no static parameters of its own whose clause bounds its trait's parameter.
  3. [defect] {the checker: type-variable receivers} A bound that is another type variable is not read, since the checker refuses the call first (R-1093).
  4. [tests] {the code generator: type-variable receivers} `TypeVariableReceiverGenericMethod`.
  5. [pointer] Detail in `rung-type-variable-receiver/REPORT.md`.
- Overlaps:
  - 1-2: none found for the cast [type variable]; F-256 and F-250 read `where` clauses in the checker, another phase.
  - 3: none in FACTS [R-1093]; the skill's `compiler.md:174` (scout 5).
- Checks: test found; R-1093 NEGATIVE-VERIFIED, agrees (scout 4). No stale finding.
- Shape: one subject (the code generator: type-variable receivers).
- Title: states the compile; the body serves it.
~~~

### F-393
- The map's line: F-393 · rewritten in place: "the code generator: bytecode verification and local scope" (owner) · cut: detail 6; history 2 · defects: R-1054 (5) · check: a ledger row's status disagrees · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-verify "the code generator: bytecode verification and local scope", owner F-393 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Claims to move out of the entry, by kind: history 2; detail 6.
- Defect: claim 5, ledger row 1054.
- Today's checks: a ledger row's status disagrees.
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (not in this chunk, chunk runtime), F-352 (not in this chunk, chunk runtime), F-378 (in this chunk), F-390 (not in this chunk, chunk runtime), F-396 (not in this chunk, chunk runtime), F-409 (in this chunk).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-291 (not in this chunk, chunk overloading), F-369 (in this chunk), F-378 (in this chunk), F-398 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role history, fate cut
  - claim 3: role evidence, fate stays
  - claim 4: role claim, fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate cut
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-393, "The code generator keeps a local variable in its environment for the rest of its block only ..."

- Claims:
  1. [property] {the code generator: local variable scope} `CodeGen.forLocalVarDecl` adds a declaration's bindings to the environment of its body only, after the initializer, so a later closure or task reads no slot of a nested block's bindings.
  2. [history] {the code generator: local variable scope} Before, such a closure captured an arm's slot, unset on the other path, and failed 'VerifyError: Bad local variable type' (R-1078, with R-983's coercion parameter `r`).
  3. [history] {the code generator: bytecode verification} In one run on a scratch copy with the rehearsal patch less its stand-in for R-1078, `Hello` ran against the one library with the verifier on.
  4. [detail] {the code generator: bytecode verification} Over that copy, ASM's verifier refused none of `FortressLibrary`'s 4,694 methods and 2 in all, both in `RangeInternals` (R-1054), with 1,092 template classes skipped.
  5. [defect] {the code generator: bytecode verification} Two methods of `RangeInternals` fail ASM's verifier (R-1054).
  6. [detail] {the code generator: local variable scope} `CodeGen.java:4904-4910`.
  7. [tests] {the code generator: local variable scope} `BlockBindingScopeCompiled`.
  8. [pointer] Detail in `rung-label-local-verify/REPORT.md`.
- Overlaps:
  - 1: none found [R-1078, Bad local].
  - 5: F-378 ("an object's method overloaded at a pair (R-1054)") [R-1054].
  - 3-5: F-352 (verifier off), F-396, F-390 (verifier on) [verifier].
- Checks: test found; the rehearsal patch not checked; R-983 NEGATIVE-BOUNDED, 1054 NEGATIVE-VERIFIED; the entry refers to "its stand-in for R-1078" without saying the row is FIXED: a ledger row's status disagrees (scout 4; stale, F-393).
- Shape: several subjects: the code generator: local variable scope; the code generator: bytecode verification.
- Title: states the scope rule; the body serves it, with a scratch-copy verification run (3-5) on another question.
~~~

### F-394
- The map's line: F-394 · rewritten in place: "the checker: inheritance, override and getters" (owner F-88) · defects: R-1094 (3); R-1097 (4); R-375, R-1097 (5); R-1095 (7) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: C-inherit "the checker: inheritance, override and getters", owner F-88 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Defect: claim 3, ledger row 1094.
- Defect: claim 4, ledger row 1097.
- Defect: claim 5, ledger rows 375, 1097.
- Defect: claim 7, ledger row 1095.
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (in this chunk), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-147 (not in this chunk, chunk overloading), F-315 (not in this chunk, chunk sizes), F-400 (in this chunk).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-406 (in this chunk), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role condition, fate stays
  - claim 4: fate stays
  - claim 5: role condition, fate stays
  - claim 6: fate stays
  - claim 7: fate stays
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-394, "The compiled checker checks the return type of a getter declared in a trait or an object against the getter that it keeps from being inherited ..."

- Claims:
  1. [property] {the checker: getter return types} At the same parameter types, a pair of getters is checked by the Return Type Rule as a pair of methods is, each receiver read as the plain type that declares it (P-146, P-157).
  2. [property] {the checker: getter return types} So a narrowing getter below a self-typed trait compiles, and a widening one is refused, also where its return type is inferred.
  3. [defect] {the checker: self-typed traits} A dotted method so redeclared reads the trait's receiver as the intersection and is refused where it narrows, against P-146 and P-157 (R-1094).
  4. [defect] {the checker: getter return types} An object expression's getter or dotted method is not checked so (R-1097).
  5. [defect] {the code generator: object expressions} The code generator stops at 'Can't compile ObjectExpr' (R-375), so no compiled program reaches R-1097.
  6. [property] {the library: getter return types} In the one library's fourteen components no getter widens, so the count and the distance stay 0.
  7. [defect] {the library: getter return types} The library's other components still hold some widening getters (R-1095).
  8. [tests] {the checker: getter return types} `XXXGetterReturnTypeNotSubtype`, `XXXInferredGetterReturnTypeNotSubtype`, `SelfTypedGetterNarrowedReturn`.
  9. [pointer] Detail in `rung-widening-getter/REPORT.md` and `SKEPTIC.md`.
- Overlaps:
  - 1-2: F-225 ("a getter so redeclared reads the plain type and compiles (F-394)") [getter].
  - 3: F-225 ("in the Return Type check of a dotted method redeclared below the trait (R-1094)") [R-1094].
  - 5: none in FACTS [R-375, ObjectExpr]; the skill's `compiler.md` lists the construct.
  - 6, 7: none found [R-1095].
- Checks: tests found; R-375, R-1094, R-1095, R-1097 NEGATIVE-VERIFIED, agree (scout 4). No stale finding.
- Shape: several subjects: the checker: getter return types; the checker: self-typed traits; the code generator: object expressions; the library: getter return types.
- Title: states the check and its gap at object expressions; the body serves it.
~~~

### F-409
- The map's line: F-409 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · defects: no row named (6) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 7, 8).
- Defect: claim 6, ledger row .
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (not in this chunk, chunk runtime), F-352 (not in this chunk, chunk runtime), F-378 (in this chunk), F-390 (not in this chunk, chunk runtime), F-393 (in this chunk), F-396 (not in this chunk, chunk runtime).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (in this chunk), F-325 (in this chunk), F-354 (not in this chunk, chunk export), F-372 (in this chunk), F-399 (in this chunk), F-400 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
  - claim 7: role evidence, fate stays
  - claim 8: fate stays
- Its claims, from claims-checker-5.md, word for word:

~~~
## F-409, "A class that the code generator writes holds each method once by name and descriptor ..."

- Claims:
  1. [property] {the code generator: methods written once} A bridge, a forwarder to an inherited body and a dispatch method among inherited declarations are written only where the class's own methods leave the name and descriptor free.
  2. [property] {the code generator: methods written once} One bridge that two parents give is written once.
  3. [detail] {the code generator: methods written once} The class writer keeps the record and holds those methods to the class's end (`CodeGenClassWriter.java`).
  4. [property] {the specification: method declarations} It follows the specification's "Method Declarations": a declaration of the type itself replaces an inherited one at the same parameter types.
  5. [history] {the code generator: methods written once} The one library's 2208 classes held 25 methods twice on the base and hold none.
  6. [defect] {the code generator: methods written once} Two methods whose descriptors become equal only at a generic class's instance are not caught.
  7. [tests] {the code generator: methods written once} Four `one_library_tests` and `TraitBridgesWrittenOnce.test`.
  8. [pointer] Detail in `rung-one-library-run-walls/REPORT.md` and its `SKEPTIC.md`.
- Overlaps:
  - 1, 2: F-352 ("a method written twice (R-990)", fixed) [twice]; F-400 ("at each hidden declaration's JVM signature, a bridge that runs it"), F-378 (two bridges join a boxed tuple) [bridge].
  - 6: none found; no ledger row named.
- Checks: all found; `SKEPTIC.md`'s heading not checked (scout 1, 4). No stale finding.
- Shape: one subject (the code generator: methods written once).
- Title: states the rule; the body serves it, with an open gap (6) that names no row.
~~~

### F-362
- The map's line: F-362 · rewritten in place: "both paths: the sum and product signs and operator headers" (owner) · defects: R-42 (4) · refreshed (was split).
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: B-sumsign "both paths: the sum and product signs and operator headers", owner F-362 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 4, ledger row 42.
- Group of overlap O86, "The sum sign at the model's lines": microGPT's sum lines; with F-58 (not in this chunk, chunk runtime), F-59 (not in this chunk, chunk inference).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: fate stays
  - claim 7: role requirement, fate stays
  - claim 8: role requirement, fate stays
  - claim 9: role evidence, fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-362 "The signs for sum and product are accumulators, and an api's operator header takes what a component's takes"

Claims:
1. U+2211 and U+220F parse as `SUM` and `PROD` in a reduction and in an operator's declaration, and are no `Op` anywhere — both paths: the sum and product signs — property
2. So a program's own `opr ∑` declares `BIG +` — both paths: the sum and product signs — property
3. An infix or postfix use of either sign is a `Syntax Error` — both paths: the sum and product signs — property
4. `opr ∑` in an import's list is a `Syntax Error`, a gap (R-42) — both paths: the sum and product signs — defect
5. An api declares `opr (x: T)^T` and the other postfix exponent operators as a component does — both paths: operator declarations in an api — property
6. The build after a grammar edit regenerates the two tracked parsers, and the edit's commit holds them — the repository: generated parsers — property
7. On both paths a model line can write `∑` for `SUM`, and the helper file's api can declare `^T` — the repository: microGPT's lines — property
8. C4 does both, at `MicroGptFlat.fss:23`, `:38`, `:47` and `FlatArrays.fsi:30-31` — the repository: microGPT's lines — detail
9. No test applies the sign to an array; the model's lines 23 and 47 do, and its quick check passes under walk — the harness and the gate: coverage of the sum sign — detail
10. Tests `SumSignAccumulator`, `ApiPostfixExponentOp` and their compiled twins — both paths: the sum and product signs — tests
11. Detail in `rung-parser-declarations/REPORT.md` — both paths: the sum and product signs — pointer

Overlap:
- 1, 2, 3: F-58 and F-59 name `∑` for `SUM` at the model's lines (F-58: "`∑` for `SUM`) add no site"; F-59: "`∑[j <- 0#i] matCount(j)`"). Searched [∑], [SumSign], [U+2211].
- 4: none found. Searched [R-42].
- 5: none found. Searched [ApiPostfixExponent], [^T` is declared].
- 6: none found. Searched [regenerat], [parser/Fortress.java], [TemplateParser].
- 7: F-58 (the model's sites under the checker, which these spellings leave unchanged). Searched [∑].

Checks: sound as checked; R-42 NEGATIVE-VERIFIED agrees.

Shape: several subjects (both paths: the sum and product signs; both paths: operator declarations in an api; the repository: generated parsers; the repository: microGPT's lines).
Title: two unrelated parser facts joined by "and"; the body serves both halves, and adds the rule on tracked parsers, which serves neither.
~~~

### F-363
- The map's line: F-363 · rewritten in place: "both paths: math items after a primary" (owner) · defects: no row named (9); R-1163 (14) · check: see its claims file · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-mathitems "both paths: math items after a primary", owner F-363 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14).
- Defect: claim 9, ledger row .
- Defect: claim 14, ledger row 1163.
- Today's checks: c9 names no row; a writer checks whether the grammar allows a selector after a superscript before it is called a defect..
- Group of overlap O82, "Math items after a primary": superscript and subscript on both paths; with F-387 (in this chunk), F-398 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role mechanism, serves 1, fate stays
  - claim 7: role mechanism, serves 2, fate stays
  - claim 8: role requirement, serves 1, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role condition, serves 1, fate stays
  - claim 11: role condition, serves 1, fate stays
  - claim 12: role evidence, serves 1, 2, 3, 14, fate stays
  - claim 13: role evidence, serves 1, fate stays
  - claim 14: role claim, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-363, "A superscript follows a dotted access and a parenthesised call on both paths"

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-363 · split: keeps "both paths: math items after a primary" (owner) · parts: "the model program: its lines on both paths" (8) to a new entry · out: history 6 · defects: no row named (9).
- Now: F-363 · rewritten in place: "both paths: math items after a primary" (owner) · defects: no row named (9); R-1163 (14) · check: see its claims file · refreshed (was split).
- Claims:
  - c1 · property · claim · both paths: math items after a primary · `p.wq^T`, `B.n^2`, `B.f()^T` and `B.data[5]^2` parse as the operator applied to the whole dotted primary to its left → stays
  - c2 · property · claim · both paths: math items after a primary · `(f(x))^T`, `(f(x))!` and `(a^b)!` run under walk as they do compiled → stays
  - c3 · property · condition of c1 · both paths: math items after a primary · `f(x)^T` and `f(x)^2` stay a static error on both paths, with walk's and the checker's messages → stays
  - c4 · property · mechanism of c1 · both paths: math items after a primary · The parser reads a primary with a dot as the front of the math items that follow it (`Expression.rats:386-400`) → stays
  - c5 · property · condition of c4 · both paths: math items after a primary · So a subscript, a parenthesised item or a tight identifier after a dotted method call parses too, and one test compiles a subscript, `Maker.f()[5]^2` → stays
  - c6 · history · mechanism of c1 · both paths: math items after a primary · The parser builds for a single item the node kind that the parenthesised spelling built, so neither the checker nor the code generator changed → stays
  - c7 · property · mechanism of c2 · both paths: math items after a primary · Walk's postfix branch evaluates an operand in parentheses as one expression (`Evaluator.java:965-970`) → stays
  - c8 · property · requirement of c1 · both paths: math items after a primary · So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx` → stays
  - c9 · defect · condition of c1 · both paths: math items after a primary · A selector after a superscript, `B.data^T.v`, is still a syntax error → stays
  - c10 · pointer · condition of c1 · both paths: math items after a primary · A superscript after a subscript that is a math item of its own compiles and runs under walk (F-387, F-398) → stays
  - c11 · property · condition of c1 · both paths: math items after a primary · In `B.data[5]^2` the subscript is part of the dotted primary → stays
  - c12 · tests · evidence of c1, c2, c3, c14 · both paths: math items after a primary · Tests: three walk tests and three compiled tests → stays
  - c13 · pointer · evidence of c1 · both paths: math items after a primary · Detail in `rung-superscript-after/REPORT.md` → stays
  - c14 · defect · claim · both paths: math items after a primary · Without parentheses a postfix operator after an exponentiation applies to the power under walk as compiled, so `n^2!` runs; after a subscripted element, `a[1]^2!`, walk still refuses it, though it compiles (R-1163). → stays; description to R-1163
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-363; a claim new at the base names its overlaps in its sentence.
- Checks: c9 names no row; a writer checks whether the grammar allows a selector after a superscript before it is called a defect.
- Shape: one subject. Title: a superscript follows a dotted access and a parenthesised call on both paths (c1, c2); the body serves it.
- Note: c8, what c1 lets a model line write, serves c1 and stays: this entry gives nothing to "the model program: its lines on both paths". c6's first half (the parser builds the parenthesised spelling's node) is the mechanism a worker needs; its "neither changed" is history for the writer to drop. c14's workaround goes to R-1163.
~~~

### F-369
- The map's line: F-369 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner) · cut: detail 8 · defects: R-1011 (6); R-1029 (10); R-1031 (11) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-tuples "both paths: tuple bindings and tuple parameters", owner F-369 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13).
- Claims to move out of the entry, by kind: detail 8.
- Defect: claim 6, ledger row 1011.
- Defect: claim 10, ledger row 1029.
- Defect: claim 11, ledger row 1031.
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-291 (not in this chunk, chunk overloading), F-378 (in this chunk), F-393 (in this chunk), F-398 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role condition, serves 1, fate stays
  - claim 4: role mechanism, serves 1, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 5, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role requirement, serves 7, fate cut
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role condition, serves 3, fate stays
  - claim 11: role condition, serves 1, fate stays
  - claim 12: role evidence, serves 1, 10, fate stays
  - claim 13: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-369, "A top-level tuple binding compiles: each name is a top-level variable of its element's ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-369 · split: keeps "both paths: tuple bindings and tuple parameters" (owner) · parts: "the model program: its lines on both paths" (7) to a new entry · out: history 10, 11; detail 8 · defects: R-1011 (6).
- Now: F-369 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner) · cut: detail 8 · defects: R-1011 (6); R-1029 (10); R-1031 (11) · refreshed (was split).
- Claims:
  - c1 · property · claim · both paths: tuple bindings and tuple parameters · A top-level tuple binding compiles: each name is a top-level variable of its element's type, and the right side is evaluated once, at the first read of any name → stays
  - c2 · property · mechanism of c1 · both paths: tuple bindings and tuple parameters · The checker gives the tuple rebuilt from the checked elements its tuple type, from which each name's thunk reads its own (`Decls.scala:272-277`) → stays
  - c3 · property · condition of c1 · both paths: tuple bindings and tuple parameters · Where only some names declare a type and the right side is no tuple expression of as many elements, the checker checks the right side again against each name's type (`Decls.scala:324-336`) → stays
  - c4 · property · mechanism of c1 · both paths: tuple bindings and tuple parameters · The code generator keeps the right side's value in a hidden class `<Component>$tuple$<first name>` and gives each name its own class, reading its element by the tuple's typed getter; a wildcard binds nothing → stays
  - c5 · property · condition of c1 · both paths: tuple bindings and tuple parameters · Every compiled top-level variable is initialized at its first read, not at load as under walk → stays
  - c6 · defect · condition of c5 · both paths: tuple bindings and tuple parameters · So a binding of wildcards alone never evaluates its right side (R-1011) → stays; description to R-1011
  - c7 · property · requirement of c1 · both paths: tuple bindings and tuple parameters · A model line of this form compiles as written, lines 17 to 19 among them, and a name bound so is typed as a single binding's is → stays
  - c8 · detail · requirement of c7 · both paths: tuple bindings and tuple parameters · `MicroGptFlat.fss:72`, `beta1 m`, is a new checker site against the one library (F-58) → cut
  - c9 · pointer · condition of c1 · both paths: tuple bindings and tuple parameters · Under walk the same right side runs once too: a tuple expression binds each name to its own element, any other right side a temporary at the names' types (F-398). → stays
  - c10 · history · condition of c3 · both paths: tuple bindings and tuple parameters · The checker checks a local tuple binding's declared names beside untyped names in the same way (R-1029, fixed) → stays; description to R-1029
  - c11 · history · condition of c1 · both paths: tuple bindings and tuple parameters · A typed tuple binding over an `if` with tuple branches compiles (R-1031, fixed) → stays; description to R-1031
  - c12 · tests · evidence of c1, c10 · both paths: tuple bindings and tuple parameters · Tests: four compiled tests, and two more for the local binding → stays
  - c13 · pointer · evidence of c1 · both paths: tuple bindings and tuple parameters · Detail in `rung-tuple-binding/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-369; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a top-level tuple binding compiles, each name a top-level variable, the right side evaluated once at the first read (c1); the body serves it.
- Note: c7, what c1 means for the model's lines, stays; this entry gives nothing to "the model program: its lines on both paths". c8, a checker site of the model, is F-58's to hold and is cut. c10 and c11 state present properties with their tests; only their "(row N, fixed)" is history.
~~~

### F-372
- The map's line: F-372 · rewritten in place: "the code generator: the classes of traits and objects" (owner) · defects: R-1037 (6) · refreshed.
- Shape: several subjects. Disposition: rewritten.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10).
- Defect: claim 6, ledger row 1037.
- Group of overlap O64, "The trait table and api traits": entries naming each trait; with F-338 (in this chunk), F-352 (not in this chunk, chunk runtime), F-391 (in this chunk).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (in this chunk), F-325 (in this chunk), F-354 (not in this chunk, chunk export), F-399 (in this chunk), F-400 (in this chunk), F-409 (in this chunk).
- Sent here by the map: claim 8 of F-352 (not in this chunk, chunk runtime), subject "the code generator: the classes of traits and objects", owner F-372.
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role requirement, fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role condition, fate stays
  - claim 7: role claim, fate stays
  - claim 8: fate stays
  - claim 9: role evidence, fate stays
  - claim 10: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-372 "The code generator writes each inherited method once into a trait's or an object's class"

Claims:
1. For a trait's or object's class the code generator leaves out each declaration that a type strictly below redeclares at the same parameter types, self apart, and runs the lowest type's declaration — the code generator: inherited methods in a class — property
2. A dispatch method's gathering still compares declarations as schemas over each trait's own bounds, not at the instance — the code generator: functional method dispatch — property
3. So the choice is a relation between two declarations, and the library's shape of P-47 (`MAX` in `StandardMinMax`, `StandardTotalOrder` and a type below) does not stop a class at load (R-990, fixed) — the code generator: inherited methods in a class — history
4. A method that an imported api's trait declares without `abstract` counts as a body in that trait's class, so a trait not first in an extends clause gives its body (R-732, fixed) — the code generator: inherited methods in a class — property
5. The batch's planner chose both readings as defaults, and the curator has not decided them — the code generator: inherited methods in a class — choice
6. By the traits chapter, an object that reaches one method along two paths, one through a trait that redeclares it, inherits both declarations, and the checker refuses that form where the traits are self-typed and generic (R-1037) — the checker: inherited declarations on two paths — defect (R-1037)
7. A functional method with self not first is written once, not again beside the dispatch method of its name (R-571, fixed), so such a class loads — the code generator: functional method dispatch — history
8. Its dispatch method reads each argument at its own local (F-399) — the code generator: functional method dispatch — pointer
9. Tests: four compiled tests — the code generator: inherited methods in a class — tests
10. Detail in `rung-method-forwarders/REPORT.md` — the code generator: inherited methods in a class — pointer

Overlap:
- 1, 4: F-409 ("A class that the code generator writes holds each method once …: a bridge, a forwarder to an inherited body and a dispatch method among inherited declarations are written only where …"); F-352 (R-990 and R-732 as hacks of the scratch tree, "a method written twice (R-990)"). Searched [inherited method], [R-990], [R-732], [same parameter types].
- 2: F-409 (dispatch method among inherited declarations); F-354 (the order of a dispatch method's tests). Searched [dispatch method].
- 5: none found. Searched [planner chose both].
- 6: none found. Searched [R-1037], [TraitMethodDiamond].
- Skill: none (scout item 5).

Checks: sound as checked; R-571, R-732 and R-990 FIXED, R-1037 NEGATIVE-VERIFIED, agree.

Shape: several subjects (the code generator: inherited methods in a class; the code generator: functional method dispatch; the checker: inherited declarations on two paths), with a planner's choice.
Title: inherited methods written once, the lowest declaration, and forwarding to an api trait's body; the body serves it, and adds the self-not-first repair, which F-399 owns.
~~~

### F-378
- The map's line: F-378 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner F-369) · defects: R-1054 (7); R-1055 (8); R-1056 (9) · refreshed (was split).
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: B-tuples "both paths: tuple bindings and tuple parameters", owner F-369 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 7, ledger row 1054.
- Defect: claim 8, ledger row 1055.
- Defect: claim 9, ledger row 1056.
- Group of overlap O66, "Bytecode verification": verify errors under the one library; with F-34 (not in this chunk, chunk runtime), F-352 (not in this chunk, chunk runtime), F-390 (not in this chunk, chunk runtime), F-393 (in this chunk), F-396 (not in this chunk, chunk runtime), F-409 (in this chunk).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-291 (not in this chunk, chunk overloading), F-369 (in this chunk), F-393 (in this chunk), F-398 (in this chunk).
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
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-378 "A compiled method's JVM parameters follow its declaration, and two bridges join an instance's boxed tuple to a body's elements"

Claims:
1. One parameter of a declared tuple type is the tuple's elements, one JVM parameter each — the code generator: tuple parameters — property
2. One parameter whose declared type names a type parameter is one boxed JVM parameter at every instance, a tuple among them — the code generator: tuple parameters — property
3. The code generator writes a method of the boxed signature that calls a body at the tuple type with the elements — the code generator: tuple parameters — property
4. The class loader writes, in an instantiated class, a method of the elements beside a method whose template's parameter the instance makes a tuple — the compiled runtime: class loader instantiation — property
5. A dotted call passes the tuple boxed where the receiver's type holds only declarations whose parameter is a type parameter — the code generator: tuple parameters — property
6. So the shape of the one library's arrays of rank 2 and 3 compiles and runs against the prelude; the one library's own arrays run compiled only after the switch-over — the library: arrays of rank 2 and 3 — property
7. An object's method overloaded at a pair still fails (R-1054) — the code generator: tuple parameters — defect (R-1054)
8. An object's one pair value parameter still fails (R-1055) — the code generator: tuple parameters — defect (R-1055)
9. A generic operator applied to a pair still fails (R-1056) — the code generator: tuple parameters — defect (R-1056)
10. Test `TupleIndexMethodCompiled.test` — the code generator: tuple parameters — tests
11. Detail in `rung-tuple-parameter/REPORT.md`, which names the bridges' members — the code generator: tuple parameters — pointer

Overlap:
- 1 to 5: none found in FACTS. Searched [tuple parameter], [boxed tuple]. F-128 and F-137 name a tuple parameter under walk only. Skill: `compiler.md:135` states 1.
- 6: F-89, F-91 (the one library's ranges of rank 2 and 3); F-352 ("an array of rank 2 or 3 (R-992, fixed since)"). Searched [rank 2].
- 7: F-393 (R-1054: "2 methods in all, both in `RangeInternals`"). Searched [R-1054].
- 8: none found. Searched [R-1055].
- 9: F-291 ("applied to a tuple (R-1056)"). Searched [R-1056].

Checks: sound as checked; R-1054, R-1055, R-1056 NEGATIVE-VERIFIED agree.

Shape: one subject (the code generator: tuple parameters), with a class-loader part.
Title: the JVM parameters of a tuple parameter and the two bridges; the body serves it.
~~~

### F-387
- The map's line: F-387 · merged into F-363: one subject over both paths with F-363.
- Shape: one subject. Disposition: merged. Merged into F-363 (in this chunk): one subject over both paths with F-363.
- Subjects of its claims: B-mathitems "both paths: math items after a primary", owner F-363 (claims 1, 2, 3, 4, 5).
- Group of overlap O82, "Math items after a primary": superscript and subscript on both paths; with F-363 (in this chunk), F-398 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate move F-363
  - claim 2: fate move F-363
  - claim 3: fate move F-363
  - claim 4: role evidence, fate move F-363
  - claim 5: fate move F-363
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-387 "The compiled path compiles a primary whose math items all apply in turn to its front"

Claims:
1. The compiled path compiles `x[5]^2` as `(x[5])^2` and `g[1][2]` as `(g[1])[2]`, and `x[5]k` as `(x[5]) k` — the checker: subscript as a math item — property
2. The checker checks the one application that the reassociation leaves, at the expected type, and writes each subscript as a call of the subscript operator's method (`Operators.scala`) — the checker: subscript as a math item — property
3. Walk runs these forms too (F-398), so a program for both paths may write them unparenthesised — both paths: subscript as a math item — pointer
4. Test `SubscriptThenSuperscriptCompiled.test` — the checker: subscript as a math item — tests
5. Detail in `rung-checker-small-gaps/REPORT.md`, item 2 — the checker: subscript as a math item — pointer

Overlap:
- 1, 2: F-398 ("`x[5]^2` is `(x[5])^2` … under walk as on the compiled path (F-387)"); F-363 (a superscript after a subscript, and `B.data[5]^2`). Searched [math item], [x[5]]. Skill: `tests-writing.md:34`.

Checks: sound as checked.

Shape: one subject (the checker: subscript as a math item).
Title: the compiled reassociation of math items after a subscript; the body serves it.
~~~

### F-389
- The map's line: F-389 · stays as it is: "the code generator: closure class names" (owner) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: G-closure "the code generator: closure class names", owner F-389 (claims 1, 2, 3, 4, 5, 6).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: role condition, fate stays
  - claim 3: fate stays
  - claim 4: role evidence, fate stays
  - claim 5: role evidence, fate stays
  - claim 6: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-389 "The code generator names the class of a function expression or a local function by its component and its source span"

Claims:
1. The code generator names a closure's class by its component and source span, and a later one at a span already named takes `#2`, `#3`, in the order the code generator meets them — the code generator: closure class names — property
2. Closures share a span in three forms: a conditional operator's thunk and a reduction that is its operand, a binding `if`'s else thunk over a reduction, and an arrow coercion's wrapper around a function expression; the thunk or wrapper keeps the plain name — the code generator: closure class names — detail
3. The names are made once per compile of a component (`NamingCzar.gensymArrowClassName`, `CodeGen.closureClassNames`), so they are the same from compile to compile and under another identity-hash mode — the code generator: closure class names — property
4. So F-34's measure emits the one library's `LexicographicOrder` — the code generator: measure on the one library — history
5. Tests: three tests — the code generator: closure class names — tests
6. Detail in `rung-closure-name-once/REPORT.md` — the code generator: closure class names — pointer

Overlap:
- 1, 2: F-352 ("a closure class written twice (R-315)"); F-320 (a block's local functions as closure classes). Searched [closure class], [gensym], [#2].
- 3: F-354 ("Under another hash mode 18 of `CompilerBuiltin`'s 312 classes differ": the order of methods, a related claim of determinism). Searched [hash mode], [hashCode].

Checks: sound as checked.

Shape: one subject (the code generator: closure class names).
Title: closure classes named by component and span, with `#2` for a shared span; the body serves it.
~~~

### F-398
- The map's line: F-398 · merged into F-369: walk's twin of F-369's tuple binding; its math-item claim and that claim's mechanism go to F-363 · parts: "both paths: math items after a primary" (1 with 2) to F-363, copying 10-12 · defects: R-1105 (9) · refreshed.
- Shape: several subjects. Disposition: merged. Merged into F-369 (in this chunk): walk's twin of F-369's tuple binding; its math-item claim and that claim's mechanism go to F-363.
- Subjects of its claims: B-mathitems "both paths: math items after a primary", owner F-363 (claims 1, 2); B-tuples "both paths: tuple bindings and tuple parameters", owner F-369 (claims 3, 4, 5, 6, 7, 8, 9, 10, 11, 12).
- A part goes to another entry: claim 1, subject "both paths: math items after a primary", owner F-363, to F-363 (in this chunk).
- Defect: claim 9, ledger row 1105.
- Group of overlap O82, "Math items after a primary": superscript and subscript on both paths; with F-363 (in this chunk), F-387 (in this chunk).
- Group of overlap O83, "Tuples": tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056); with F-58 (not in this chunk, chunk runtime), F-89 (not in this chunk, chunk arrays), F-91 (not in this chunk, chunk arrays), F-291 (not in this chunk, chunk overloading), F-369 (in this chunk), F-378 (in this chunk), F-393 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-363
  - claim 2: role mechanism, serves 1, fate move F-363
  - claim 3: role claim, fate move F-369
  - claim 4: role mechanism, serves 3, fate move F-369
  - claim 5: role condition, serves 3, fate move F-369
  - claim 6: role condition, serves 3, fate move F-369
  - claim 7: role condition, serves 3, fate move F-369
  - claim 8: role claim, fate move F-369
  - claim 9: role condition, serves 3, fate move F-369
  - claim 10: role requirement, serves 1, 3, fate move F-369, copies F-363
  - claim 11: role evidence, serves 1, 3, fate move F-369, copies F-363
  - claim 12: role evidence, serves 1, 3, fate move F-369, copies F-363
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-398, "Walk applies a subscript that is a math item with all its indices, and binds a tuple ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-398 · merged into F-369: walk's twin of F-369; its math-item claims go to F-363 · parts: "both paths: math items after a primary" (1) to F-363 · out: detail 2, 4 · defects: R-1105 (9).
- Now: F-398 · merged into F-369: walk's twin of F-369's tuple binding; its math-item claim and that claim's mechanism go to F-363 · parts: "both paths: math items after a primary" (1 with 2) to F-363, copying 10-12 · defects: R-1105 (9) · refreshed.
- Claims:
  - c1 · property · claim · both paths: math items after a primary · Under walk `x[5]^2`, `m[3,7]^2`, `g[3][7]` and `x[5]k` reassociate as on the compiled path (F-387) → moves to F-363
  - c2 · detail · mechanism of c1 · both paths: math items after a primary · `evalAndInvokeMethod`, the one helper of `mathItemApplication`, evaluates every index as `forSubscriptExpr` does (`Evaluator.java:1069-1071`) → moves to F-363
  - c3 · property · claim · both paths: tuple bindings and tuple parameters · A tuple binding at the top level or as a field runs its right side once: a tuple expression of as many elements binds each name to its own element, and any other right side binds a temporary at the names' types, read through the desugarer's `Local` or `Member` reference → moves to F-369
  - c4 · detail · mechanism of c3 · both paths: tuple bindings and tuple parameters · Source lines of `DesugarerVisitor.java` → moves to F-369
  - c5 · pointer · condition of c3 · both paths: tuple bindings and tuple parameters · Walk does as the compiled path does (F-369) → moves to F-369
  - c6 · property · condition of c3 · both paths: tuple bindings and tuple parameters · A numeral converts to its name's declared type, as at a single binding → moves to F-369
  - c7 · property · condition of c3 · both paths: tuple bindings and tuple parameters · Where such a right side does not convert, walk's message names the temporary, not the name → moves to F-369
  - c8 · choice · claim · both paths: tuple bindings and tuple parameters · This message is a worker's choice, not a decision of the curator → moves to F-369
  - c9 · defect · condition of c3 · both paths: tuple bindings and tuple parameters · An array literal inside a right side that is not a tuple expression, bound at an array type, is not built and stops at load (R-1105) → moves to F-369; description to R-1105
  - c10 · property · requirement of c1, c3 · both paths: tuple bindings and tuple parameters · So a program for both paths writes these forms unparenthesised, and binds a call's tuple to names directly → moves to F-369; copied to F-363
  - c11 · tests · evidence of c1, c3 · both paths: tuple bindings and tuple parameters · Tests: four walk tests → moves to F-369; copied to F-363
  - c12 · pointer · evidence of c1, c3 · both paths: tuple bindings and tuple parameters · Detail in `rung-walk-subscript-tuple-binding/REPORT.md` → moves to F-369; copied to F-363
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-398; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: walk applies a subscript that is a math item with all its indices (c1), and binds a tuple binding's names from one run of its right side (c3).
- Note: c2, the mechanism of c1, now goes with it to F-363; on 2026-11-24 it was "out".
~~~

### F-399
- The map's line: F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: detail 3 · defects: R-724 (5); R-594 (6) · refreshed.
- Shape: one subject. Disposition: rewritten.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9).
- Claims to move out of the entry, by kind: detail 3.
- Defect: claim 5, ledger row 724.
- Defect: claim 6, ledger row 594.
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (in this chunk), F-325 (in this chunk), F-354 (not in this chunk, chunk export), F-372 (in this chunk), F-400 (in this chunk), F-409 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role evidence, serves 2, fate cut
  - claim 4: role condition, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role condition, serves 4, fate stays
  - claim 7: role requirement, serves 1, fate stays
  - claim 8: role evidence, serves 1, fate stays
  - claim 9: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-399, "The dispatch method of a trait's or an object's functional method reads each argument at ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-landed-3.md): F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · out: detail 3 · defects: R-724 (5); R-594 (6).
- Now: F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: detail 3 · defects: R-724 (5); R-594 (6) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: the classes of traits and objects · The dispatch method of a trait's or object's functional method is an instance method of the receiver's class, with self in local 0 and the other arguments after it in their order → stays
  - c2 · property · mechanism of c1 · the code generator: the classes of traits and objects · `OverloadSet.argumentLocal`, overridden in `ForTraitOrObject`, gives an argument before self's place the local after its own place, for type tests and casts alike → stays
  - c3 · detail · evidence of c2 · the code generator: the classes of traits and objects · Line numbers in `OverloadSet.java` → cut
  - c4 · property · condition of c1 · the code generator: the classes of traits and objects · A call reaches the dispatch method where the declaration that the top-level dispatch chooses has a more specific one below it in the type; a declaration with none below is called at its exact signature → stays
  - c5 · defect · condition of c4 · the code generator: the classes of traits and objects · It does not reach a generic functional method overloaded beside a plain one, on which the code generator stops first (R-724) → stays; description to R-724
  - c6 · defect · condition of c4 · the code generator: the classes of traits and objects · Nor a generic functional method with self not first, which dies elsewhere (R-594) → stays; description to R-594
  - c7 · property · requirement of c1 · the code generator: the classes of traits and objects · So an object or trait may overload an inherited functional method with self anywhere → stays
  - c8 · tests · evidence of c1 · the code generator: the classes of traits and objects · Tests: four compiled tests → stays
  - c9 · pointer · evidence of c1 · the code generator: the classes of traits and objects · Detail in `rung-self-not-first-dispatch/REPORT.md` → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-landed-3.md`, F-399; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: a functional method's dispatch method reads each argument at its own local, wherever self stands (c1, c2); the body serves it.
- Note: c3 holds only line numbers in a file whose method c2 names; it is cut.
~~~

### F-400
- The map's line: F-400 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the checker: inheritance, override and getters" (4 with 6, 7) to F-88 · defects: R-1106 (5); R-1107 (6); R-1108 (7); R-1109 (8) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 5, 8, 9, 10, 11); C-inherit "the checker: inheritance, override and getters", owner F-88 (claims 4, 6, 7).
- A part goes to another entry: claim 4, subject "the checker: inheritance, override and getters", owner F-88, to F-88 (in this chunk).
- Defect: claim 5, ledger row 1106.
- Defect: claim 6, ledger row 1107.
- Defect: claim 7, ledger row 1108.
- Defect: claim 8, ledger row 1109.
- Group of overlap O42, "Override and inheritance": override, provision by inheritance, getters; with F-88 (in this chunk), F-142 (not in this chunk, chunk overloading), F-145 (not in this chunk, chunk overloading), F-147 (not in this chunk, chunk overloading), F-315 (not in this chunk, chunk sizes), F-394 (in this chunk).
- Group of overlap O84, "Methods in a compiled class": inherited methods, dispatch methods, bridges; with F-88 (in this chunk), F-325 (in this chunk), F-354 (not in this chunk, chunk export), F-372 (in this chunk), F-399 (in this chunk), F-409 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: role mechanism, fate stays
  - claim 4: role claim, fate move F-88
  - claim 5: fate stays
  - claim 6: role condition, fate move F-88
  - claim 7: role condition, fate move F-88
  - claim 8: role condition, fate stays
  - claim 9: fate stays
  - claim 10: role evidence, fate stays
  - claim 11: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-400 "The code generator compiles the modifier `override` … and the checker refuses an `override` that overrides nothing"

Claims:
1. The code generator compiles `override` by the checker's table of what an override keeps from being inherited — the code generator: override — property
2. A class holds the override and, at each hidden declaration's JVM signature, a bridge that runs it; no method runs the hidden declaration, and a dispatch over the override and the declarations it does not override is still written — the code generator: override — property
3. Source names and lines: `overriddenNotProvided`, `overrideBridges`, `dumpOverloadedMethodChaining` — the code generator: override — detail
4. The checker refuses an `override` in no overriding pair of `providedAndOverridden`, equal parameter types included, as the traits chapter and walk do, with its message — the checker: override — property
5. An override of or by a method with static parameters of its own, and one in a generic type whose parameter types name a static parameter, stay code-generator walls (R-1106) — the code generator: override — defect (R-1106)
6. The checker refuses an override that overrides a declaration inherited under a conditional extension only by the clause's bound, which walk runs (R-1107) — the checker: override — defect (R-1107)
7. The checker does not check an override in an object expression (R-1108) — the checker: override — defect (R-1108)
8. Under walk an object's override hides every inherited declaration of its name (R-1109) — walk: override — defect (R-1109)
9. So a program may write `override` on the compiled path wherever no static parameter is involved — the code generator: override — property
10. Tests: three compiled tests — the code generator: override — tests
11. Detail in `rung-override-compiled/REPORT.md` — the code generator: override — pointer

Overlap:
- 1, 2, 9: F-88 ("The code generator compiles `override` by the same reading (F-400)"); F-315 (the guard of modifiers admits `override`); F-409 (bridges written only where the class needs them). Searched [`override`], [overrideBridges], [providedAndOverridden].
- 4: F-147 ("Walk refuses an `override` that overrides nothing"); F-142, F-145 (walk's checks around `override`). Searched [`override`]. Skill: `revival-changes.md:32`, `compiler.md:84`.
- 5 to 8: none found. Searched [R-1106] to [R-1109].

Checks: sound as checked; R-1106, R-1107, R-1108, R-1109 NEGATIVE-VERIFIED agree.

Shape: several subjects (the code generator: override; the checker: override; walk: override).
Title: compiled `override` and the checker's refusal of an override of nothing, joined by "and"; the body serves both.
~~~

### F-406
- The map's line: F-406 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the checker: self types and intersections" (7) to F-225 · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 3, 4, 5, 6, 8, 9); C-self "the checker: self types and intersections", owner F-225 (claims 7).
- A part goes to another entry: claim 7, subject "the checker: self types and intersections", owner F-225, to F-225 (not in this chunk, chunk comprises).
- Group of overlap O48, "Self types": C[\X\] & X, casts of self, getters (R-713, R-786); with F-225 (not in this chunk, chunk comprises), F-227 (not in this chunk, chunk comprises), F-258 (not in this chunk, chunk overloading), F-277 (not in this chunk, chunk overloading), F-318 (not in this chunk, chunk overloading), F-377 (not in this chunk, chunk comprises), F-385 (not in this chunk, chunk sizes), F-394 (in this chunk), F-408 (not in this chunk, chunk export).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: fate stays
  - claim 2: fate stays
  - claim 3: fate stays
  - claim 4: fate stays
  - claim 5: fate stays
  - claim 6: role evidence, fate stays
  - claim 7: role claim, fate move F-225
  - claim 8: role evidence, fate stays
  - claim 9: fate stays
- Its claims, from claims-landed-3.md, word for word:

~~~
## F-406 "A compiled setter's call passes its value at the field's type, and a compiled call of several declarations names an overload method that the class holds"

Claims:
1. The code generator passes the value of `c.t := v`, a call with no arrow, at the setter's parameter type at the receiver's instance (`CodeGen.setterParamType`), also on a receiver typed by a type variable whose bounds hold the setter, cast below self's trait where it has self's type (F-377) — the code generator: setters and overload methods — property
2. It writes the overload method that a call names where the checker leaves several declarations, its set split with its principal member (`for_RewriteFnOverloadDecl`) — the code generator: setters and overload methods — property
3. Where the call's arrow is not the principal member's, it writes a method at the call's signature that passes its arguments on (`forwardToPrincipal`) — the code generator: setters and overload methods — property
4. The written method is a default of the batch's plan, and the forwarder a worker's choice beyond the plan; the other way was to make each call through the trait; the curator has decided neither — the code generator: setters and overload methods — choice
5. So `c.t := High`, `s.r := self` at a listed type, `num(R)` beside `num(self)`, a call on `self` in such a trait, and a call taken by one declaration without coercion and another by a coercion run compiled — the code generator: setters and overload methods — property
6. The one library's `FortressLibrary` holds the overload methods `numerator{...}` and `denominator{...}` — the code generator: measure on the one library — detail
7. A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408) — the checker: self at a listed type — property
8. Tests: four compiled tests — the code generator: setters and overload methods — tests
9. Detail in `rung-compiled-missing-methods/REPORT.md` — the code generator: setters and overload methods — pointer

Overlap:
- 1: F-377 ("An assignment from outside an object to its `var` field passes the value at the field's type, `self` at a listed type cast to it (F-406)"). Searched [setter], [setterParamType], [`var` field].
- 2, 3, 6: F-225 ("`Integral`'s `numerator`, which each integer type declares instead"), a related site only. Searched [overload method], [forwardToPrincipal], [numerator].
- 4: none found. Searched [beyond the plan] with [forwarder].
- 7: F-408 (the checker's choice among declarations at a listed type); F-225 (narrower return type in a self-typed trait). Searched [narrower return type].

Checks: sound as checked.

Shape: several subjects (the code generator: setters and overload methods; the checker: self at a listed type), with a planner's default and a worker's choice.
Title: two code-generator facts joined by "and", the setter's value type and the overload method; the body serves both.
~~~

### F-414
- The map's line: F-414 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the compiled runtime: the cells of mutable variables and var fields" (3) to F-117, copying 4, 5 · new since 2026-11-24.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-classes "the code generator: the classes of traits and objects", owner F-372 (claims 1, 2, 4, 5); R-cells "the compiled runtime: the cells of mutable variables and var fields", owner F-374 (claims 3).
- A part goes to another entry: claim 3, subject "the compiled runtime: the cells of mutable variables and var fields", owner F-374, to F-117 (not in this chunk, chunk runtime).
- Group of overlap O98, "The cell of a compiled mutable local": the cell that holds a compiled mutable local at the top type, of arrow or tuple type; with F-117 (not in this chunk, chunk runtime).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role claim, fate move F-117
  - claim 4: role evidence, serves 1, 3, fate stays, copies F-117
  - claim 5: role evidence, serves 1, 3, fate stays, copies F-117
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-414, "The compiled path loads an object whose `extends` clause names one trait twice, and runs ..."

- Base: new since 2026-11-24.
- Now: F-414 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the compiled runtime: the cells of mutable variables and var fields" (3) to F-117, copying 4, 5 · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the code generator: the classes of traits and objects · The compiled path loads an object whose `extends` clause names one trait twice, as `object Twice extends { Tr, Tr }`, as a `Tr`. → stays
  - c2 · property · mechanism of c1 · the code generator: the classes of traits and objects · The code generator drops a repeated name of the clause and keeps the first in its place. → stays
  - c3 · property · claim · the compiled runtime: the cells of mutable variables and var fields · The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back. → moves to F-117
  - c4 · tests · evidence of c1, c3 · the code generator: the classes of traits and objects · Tests: `DuplicateExtendsEntry`, `TupleLocalVarCompiled`. → stays; copied to F-117
  - c5 · pointer · evidence of c1, c3 · the code generator: the classes of traits and objects · Detail in `rung-codegen-runtime-small-defects/REPORT.md`, "1. What changed, and why". → stays; copied to F-117
- Overlap:
  - c1: none found (searched "twice", `DuplicateExtends`, "repeated name"). c3: F-117 (a compiled mutable variable's cell holds `Any`, so an arrow-typed variable runs; the tuple type is the same cell). Searched `TupleLocalVar`, "local `var`".
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the compiled path loads an object whose `extends` names one trait twice (c1), and runs a local `var` of a tuple type (c3).
- Note: the two claims share only the rung that fixed them. c3 goes to F-117, the entry of the same subject that states the cell's type, rather than the subject's owner F-374, which holds `var` fields.
~~~

### F-416
- The map's line: F-416 · split: keeps "both paths: an object expression's own members" (owner) · parts: "the checker: declarations that neither path builds" (1 with 2) to F-182, copying 9, 10; "walk: refusals at load of ill-formed declarations" (7) to F-419, copying 9, 10; "the tools: the build and the caches" (8) to F-100, copying 9, 10 · defects: R-26 (2) · new since 2026-11-24.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: C-unbuilt "the checker: declarations that neither path builds", owner F-182 (claims 1, 2); B-objexpr "both paths: an object expression's own members", owner F-416 (claims 3, 4, 5, 6, 9, 10); W-load "walk: refusals at load of ill-formed declarations", owner F-419 (claims 7); T-build "the tools: the build and the caches", owner F-100 (claims 8).
- A part goes to another entry: claim 1, subject "the checker: declarations that neither path builds", owner F-182, to F-182 (not in this chunk, chunk harness).
- A part goes to another entry: claim 7, subject "walk: refusals at load of ill-formed declarations", owner F-419, to F-419 (not in this chunk, chunk overloading).
- A part goes to another entry: claim 8, subject "the tools: the build and the caches", owner F-100, to F-100 (not in this chunk, chunk harness).
- Defect: claim 2, ledger row 26.
- Group of overlap O99, "Dimensions": `dim` declarations: the front end, the export check and the compiled checker's refusal (R-26); with F-282 (not in this chunk, chunk export), F-182 (not in this chunk, chunk harness).
- Group of overlap O100, "Walk's refusals at load of undeclared or cyclic names": what walk refuses at load that the compiled checker refuses statically; with F-403 (not in this chunk, chunk integers), F-419 (not in this chunk, chunk overloading).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate move F-182
  - claim 2: role condition, serves 1, fate move F-182
  - claim 3: role claim, fate stays
  - claim 4: role claim, fate stays
  - claim 5: role claim, fate stays
  - claim 6: role claim, fate stays
  - claim 7: role claim, fate move F-419
  - claim 8: role claim, fate move F-100
  - claim 9: role evidence, serves 1, 3, 4, 5, 6, 7, 8, fate stays, copies F-182, F-419, F-100
  - claim 10: role evidence, serves 1, 3, 7, 8, fate stays, copies F-182, F-419, F-100
- Its claims, from evidence/claims-landed.md, word for word:

~~~
## F-416, "The front end accepts a `dim` without its `default` clause and an object expression's own ..."

- Base: new since 2026-11-24.
- Now: F-416 · split: keeps "both paths: an object expression's own members" (owner) · parts: "the checker: declarations that neither path builds" (1 with 2) to F-182, copying 9, 10; "walk: refusals at load of ill-formed declarations" (7) to F-419, copying 9, 10; "the tools: the build and the caches" (8) to F-100, copying 9, 10 · defects: R-26 (2) · new since 2026-11-24.
- Claims:
  - c1 · property · claim · the checker: declarations that neither path builds · The front end accepts a `dim` without its `default` clause: `dim Length` gives the declaration no default unit. → moves to F-182
  - c2 · defect · condition of c1 · the checker: declarations that neither path builds · The compiled checker refuses any `dim` (R-26). → moves to F-182; description to R-26
  - c3 · property · claim · both paths: an object expression's own members · An object expression's getter at the end of a `do` block is checked as the object's getter, not as a local function, and its fields are its own names, not top-level ones. → stays
  - c4 · property · claim · both paths: an object expression's own members · The members that an object declaration holds after a method whose body is an object expression are checked as the object's. → stays
  - c5 · property · claim · both paths: an object expression's own members · An object expression in a trait's method may declare a `var` field, as an object may. → stays
  - c6 · property · claim · both paths: an object expression's own members · A local function after a nested block is checked as a local function, so `private f()` there is refused, as before any nested block. → stays
  - c7 · property · claim · walk: refusals at load of ill-formed declarations · Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.' → moves to F-419
  - c8 · property · claim · the tools: the build and the caches · `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one. → moves to F-100
  - c9 · tests · evidence of c1, c3, c4, c5, c6, c7, c8 · both paths: an object expression's own members · Eight tests, each part's own: `DimWithoutDefaultWalk`; the four object-expression tests and `XXXLocalFnModifierAfterNestedBlock`; `UndeclaredChainOperatorWalk`; `RatsTempDirJUTest`. → stays; copied to F-182, F-419, F-100
  - c10 · pointer · evidence of c1, c3, c7, c8 · both paths: an object expression's own members · Detail in `rung-front-end-build/REPORT.md`, "What changed and why, row by row", and its `SKEPTIC.md` for the `inTrait` save and the `forBlock` test. → stays; copied to F-182, F-419, F-100
- Overlap:
  - c1, c2: F-282 (c13: two `dim` static arguments never match, R-26), F-182 (declarations neither path builds). Searched `dim`, "R-26". c3 to c6: none found (searched "object expression", `inTrait`, "nested block"); F-320 holds local functions on the compiled path. c7: F-403 (c10, its pointer here). Searched `APPROX`. c8: none found (searched `getTempDir`, "rats").
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: four repairs of one rung: a `dim` without its default (c1), an object expression's own members (c3 to c6), an undeclared operator in a chain under walk (c7), the parser folder at exit (c8).
- Note: the four claims share only the rung that made them. The entry keeps the object expressions' scope, its largest part, as a new subject; the others go to their subjects' owners, each with its own test.
~~~

### F-368
- The map's line: F-368 · stays as it is: "walk: array literals" (owner) · defects: no row named (5); R-49 (8); R-1025 (9) · refreshed (was rewritten).
- Shape: one subject. Disposition: stays.
- Subjects of its claims: W-arrlit "walk: array literals", owner F-368 (claims 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11).
- Defect: claim 5, ledger row .
- Defect: claim 8, ledger row 49.
- Defect: claim 9, ledger row 1025.
- Group of overlap O89, "Array literals": constructs the code generator has no case for; with F-181 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role mechanism, serves 1, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role requirement, serves 1, fate stays
  - claim 5: role condition, serves 4, fate stays
  - claim 6: role condition, serves 1, fate stays
  - claim 7: role condition, serves 1, fate stays
  - claim 8: role condition, serves 1, fate stays
  - claim 9: role condition, serves 1, fate stays
  - claim 10: role evidence, serves 1, 6, 9, fate stays
  - claim 11: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-arrays.md, word for word:

~~~
## F-368, "Under walk a top-level array literal with a declared type is built into the library array ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-368 · rewritten in place: "walk: array literals" (owner) · out: detail 3 · defects: no row named (5); R-1022 (6); R-49 (8); R-1024, R-1025 (9).
- Now: F-368 · stays as it is: "walk: array literals" (owner) · defects: no row named (5); R-49 (8); R-1025 (9) · refreshed (was rewritten).
- Claims:
  - c1 · property · claim · walk: array literals · Under walk a top-level array literal with a declared type is built into the library array of that type, in the variable's cell. → stays
  - c2 · property · mechanism of c1 · walk: array literals · An immutable variable's literal is built when the cell is first forced, so a reader above, an importer and the type check see the array; a `var`'s is built by `forVarDecl4`. → stays
  - c3 · detail · mechanism of c1 · walk: array literals · `LazilyEvaluatedCell.getValueNull`, `BuildEnvironments.forVarDecl4`, `LHSEvaluator.topLevelArray`, `libraryArray`. → stays
  - c4 · property · requirement of c1 · walk: array literals · So a model table can be a top-level literal with a declared type, as `shp: ZZ32[9] = [...]`. → stays
  - c5 · defect · condition of c4 · walk: array literals · The code generator compiles no array literal, so such a line does not compile. → stays
  - c6 · property (on 2026-11-24 defect) · condition of c1 · walk: array literals · The declared size is checked at the top level by `forVarDecl4` and in a block by `LHSEvaluator.forLValue`, with one message. → stays
  - c7 · property · condition of c1 · walk: array literals · A field declaration of an object takes the same code. → stays
  - c8 · defect · condition of c1 · walk: array literals · An untyped top-level literal stays a paste (R-49). → stays; description to R-49
  - c9 · defect · condition of c1 · walk: array literals · A `var` bound in a block to a literal is mutable, and a literal assigned to a variable is not built (R-1025). → stays; description to R-1025
  - c10 · tests · evidence of c1, c6, c9 · walk: array literals · Six tests, from `ObjectFieldArrayLiteral` to `ArrayLiteralLocalVar`. → stays
  - c11 · pointer · evidence of c1 · walk: array literals · Detail in `rung-toplevel-array-literal/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-368; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: one subject. Title: under walk a top-level array literal with a declared type is built into the library array, in the variable's cell (c1); the body serves it.
- Note: c6 and c9's first half are properties at the base (R-1022 and R-1024 fixed). c3 names the route a worker needs. c5 points to the skill's list of what the code generator refuses, as the condition of c4.
~~~

### F-181
- The map's line: F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the code generator: what it refuses against the one library" (8) to F-34 · cut: property 9 · defects: R-701 (2); R-781 (4); R-774 (5); R-50 (8); R-1173 (11); R-812 (12); R-867 (13) · refreshed.
- Shape: several subjects. Disposition: split.
- Subjects of its claims: G-wherecg "the code generator: where clauses and contracts in a header", owner F-181 (claims 1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 14, 15); G-walls "the code generator: what it refuses against the one library", owner F-34 (claims 8); G-local "the code generator: local functions", owner F-320 (claims 9).
- A part goes to another entry: claim 8, subject "the code generator: what it refuses against the one library", owner F-34, to F-34 (not in this chunk, chunk runtime).
- Claims to move out of the entry, by kind: property 9.
- Defect: claim 2, ledger row 701.
- Defect: claim 4, ledger row 781.
- Defect: claim 5, ledger row 774.
- Defect: claim 8, ledger row 50.
- Defect: claim 11, ledger row 1173.
- Defect: claim 12, ledger row 812.
- Defect: claim 13, ledger row 867.
- Group of overlap O27, "Sizes at a where clause": the opening of where-clause variables and sizes in comprises (R-307); with F-121 (not in this chunk, chunk comprises), F-129 (not in this chunk, chunk sizes), F-140 (not in this chunk, chunk sizes), F-146 (not in this chunk, chunk sizes), F-176 (not in this chunk, chunk sizes), F-222 (not in this chunk, chunk sizes), F-251 (not in this chunk, chunk comprises), F-270 (not in this chunk, chunk comprises), F-377 (not in this chunk, chunk comprises).
- Group of overlap O46, "Where clauses": the three forms the checker builds (R-470, R-748, R-752, R-773, R-774); with F-70 (not in this chunk, chunk comprises), F-244 (not in this chunk, chunk comprises), F-250 (not in this chunk, chunk comprises), F-251 (not in this chunk, chunk comprises), F-255 (not in this chunk, chunk comprises), F-256 (not in this chunk, chunk comprises), F-281 (not in this chunk, chunk overloading), F-320 (in this chunk).
- Group of overlap O89, "Array literals": constructs the code generator has no case for; with F-368 (in this chunk).
- Each claim as the map judges it (role, serves, fate, copies):
  - claim 1: role claim, fate stays
  - claim 2: role claim, fate stays
  - claim 3: role mechanism, serves 1, fate stays
  - claim 4: role condition, serves 2, fate stays
  - claim 5: role condition, serves 1, fate stays
  - claim 6: role condition, serves 2, fate stays
  - claim 7: role condition, serves 2, fate stays
  - claim 8: role claim, fate move F-34
  - claim 9: role claim, fate cut
  - claim 10: role claim, fate stays
  - claim 11: role condition, serves 10, fate stays
  - claim 12: role condition, serves 10, fate stays
  - claim 13: role condition, serves 1, fate stays
  - claim 14: role evidence, serves 1, 2, 10, 13, fate stays
  - claim 15: role evidence, serves 1, fate stays
- Its claims, from evidence/claims-spec.md, word for word:

~~~
## F-181, "The code generator compiles a function, method, object or trait declaration that carries ..."

- Base: changed since 2026-11-24. On 2026-11-24 (claims-arrays.md): F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the checker: where clauses and conditional extension" (3) to F-250; "the code generator: local functions" (9) to F-320 · defects: R-701 (2); R-781 (4); no row named (8); R-307 (11); R-867 (13).
- Now: F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the code generator: what it refuses against the one library" (8) to F-34 · cut: property 9 · defects: R-701 (2); R-781 (4); R-774 (5); R-50 (8); R-1173 (11); R-812 (12); R-867 (13) · refreshed.
- Claims:
  - c1 · property · claim · the code generator: where clauses and contracts in a header · The code generator compiles a declaration that carries a `where` clause in its own header, emitting nothing for the clause. → stays
  - c2 · defect · claim · the code generator: where clauses and contracts in a header · It refuses every function or method with a contract (R-701). → stays; description to R-701
  - c3 · property · mechanism of c1 · the code generator: where clauses and contracts in a header · The clause's constraints are the checker's. → stays
  - c4 · defect · condition of c2 · the code generator: where clauses and contracts in a header · A trait's or object's contract is dropped by the disambiguator (R-781). → stays; description to R-781
  - c5 · pointer · condition of c1 · the code generator: where clauses and contracts in a header · F-255 says how each path reads a `where` clause on an `extends` entry (R-774). → stays; description to R-774
  - c6 · property · condition of c2 · the code generator: where clauses and contracts in a header · Walk checks a function's `requires` clause and raises `CallerViolation`. → stays
  - c7 · pointer · condition of c2 · the code generator: where clauses and contracts in a header · The skill's `compiler.md` gives the refusals and the constructs with no case. → stays
  - c8 · defect · claim · the code generator: what it refuses against the one library · An array comprehension has no case either. → moves to F-34; description to R-50
  - c9 · property · claim · the code generator: local functions · A local function compiles as a closure, except in the forms F-320 names. → cut
  - c10 · property · claim · the code generator: where clauses and contracts in a header · A trait whose `comprises` lists a type at a `where`-clause size compiles. → stays
  - c11 · defect · condition of c10 · the code generator: where clauses and contracts in a header · A call that opens its value to the size dies at load (R-1173). → stays; description to R-1173
  - c12 · property · condition of c10 · the code generator: where clauses and contracts in a header · Where a listed generic type gives a member's body, the member compiles (R-812, fixed; F-384). → stays; description to R-812
  - c13 · defect · condition of c1 · the code generator: where clauses and contracts in a header · A function's own clause that introduces a `where`-clause variable compiles, and the call dies with `NoClassDefFoundError` (R-867). → stays; description to R-867
  - c14 · tests · evidence of c1, c2, c10, c13 · the code generator: where clauses and contracts in a header · Five `WhereBound*`/`ComprisesWhere*` tests and three `XXX` tests or pairs. → stays
  - c15 · pointer · evidence of c1 · the code generator: where clauses and contracts in a header · Detail in `rung-codegen-where/REPORT.md`. → stays
- Overlap: for the claims kept from 2026-11-24, as in `../../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/claims-arrays.md`, F-181; a claim new at the base names its overlaps in its sentence.
- Checks: no finding of 2026-11-24.
- Shape: several subjects. Title: the code generator compiles a declaration with a `where` clause in its header and refuses every contract (c1, c2); the body serves it, with an array comprehension (c8) F-34's.
- Note: c3 (the clause's constraints are the checker's) is why the code generator emits nothing, so it stays and no longer moves to F-250. c9 points to F-320, which holds local functions, and is cut. c8 named no row on 2026-11-24; R-50 holds array comprehensions under walk, and the code generator's lack of a case is F-34's subject: a writer checks whether R-50 covers the compiled path.
~~~

