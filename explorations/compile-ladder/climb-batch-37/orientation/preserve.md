<!-- The orientation workflow's preservation check, update mode, for climb batch 37's landing: each admitted finding (F-225 as the ground of changes A and B, F-83 as the ground of C) checked against the new orientation.md and the destinations that admission.md names; one failure, the R-1070 sentence losing its condition "returns `self` at `X`". -->

# Preservation check: climb batch 37's update

Inputs: `orientation.md`, `admission.md` and `sources-mapping.md` in this folder; the skill's current part, `.claude/skills/fortress-repo/references/revival-changes.md` at `efc201f29`. `git diff --no-index` of the part against `orientation.md` shows exactly the three changes that `admission.md` lists (A and B at `:41` and `:43`, C after `:136`), and no other change. No probe was run. Each judgement below is by reading the record and the files cited.

## Failures

### 1. "Traits and objects", `:41`: R-1070's sentence loses its condition, and now says more than its source

Old (`revival-changes.md:41`):

> A compiled body of `T` that returns `self` at `X` runs, also from an arm of a conditional or a `case` expression, a function expression or a local function. One shape fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070). In that arm, bind `self` at the returned type, as `do r: X = self; r end`.

New (`orientation.md:41`):

> One shape of a compiled body fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070).

- In the old text, "One shape" is one shape of "a compiled body of `T` that returns `self` at `X`", and "bind `self` at the returned type" repeats the condition. The cut sentence carried it. "Of a compiled body" restores the noun, not the condition. The admission says the new words add no claim (`admission.md:89`). They do: the sentence now covers any `typecase` that mixes `self` with another value, at any type.
- The sources hold the condition:
  - R-1070's claim: the `typecase` stands "at a type that the `comprises` clause of self's trait lists". Its notes say the verifier merges the arms to `Object`, and the method returns `R`.
  - F-377: `castToTypeBelow` casts only "to a declared trait type or type variable strictly below its trait". The verifier "checks no interface type". F-377 gives an arm that is `self` beside `R(0, 0)` in a conditional at the trait type `Q` as a place "where the verifier ... needs none".
  - `sources.md:1448` extends R-1070 to `X` from regression case 35 (d). That run returned the `typecase` at `T`, an object type: 'Type 'java/lang/Object' ... is not assignable to 'QzChosen$Late''.
- So, by reading, a `typecase` with `self` and another value that stands at the trait type `T[\X\]` verifies. The new sentence says that it fails. No run of that form is on record.
- Consequence for a worker: a worker who writes such a `typecase` at the trait's own type might take it for R-1070's case. Three wrong actions follow:
  - writing an `XXX` run-time pair whose run passes, which the harness reports red;
  - recording a defect that does not exist against R-1070;
  - rewriting a body that already works.
- Fix, five words restored: "One shape of a compiled body that returns `self` at `X` fails the JVM's verification when its class loads: ...".

## Rows checked and passed

Two admitted entries, three changes, eleven claims checked.

- **A (F-225), kept claims.** The intersection type, `floor(self)` and the refused extender stay word for word, and they match F-225.
- **A, cut: "returns `self` at `X` runs ..."** This rests on R-695, R-1050 and R-1051, all `FIXED` (`6df780a7d`, `1f6c166b0`). F-377 still states the rule. No destination is needed (P-180).
- **A, cut: R-1070's workaround.** It is in R-1070's notes: "Workaround: bind `self` at the listed type in the arm, `do r: R = self; r end`."
- **A, cut: R-1052's three sentences.** R-1052 is `FIXED` at `1f6c166b0`. The generic object's limit stays in F-385 ("no test runs a generic object that lists a self-typed trait first") and in R-1052's notes. Regression case 35 ran `GLate[\String\]` compiled, and it passed (`regression/key.md`, case 35, runs).
- **B (F-225), cut: the declaration at `T`'s return type.** It is in R-1094's notes: "Workaround: the trait's return type."
- **B, cut: the pair of getters.** It is in `compiler.md:166`: "The checker also applies the rule where a type redeclares an inherited getter, with each getter's receiver read as the type that declares it". F-394 also has it: "a narrowing getter below a self-typed trait compiles". The rest of `compiler.md:166` points to "Traits and objects" for R-1094. That section still states the departure, so the pointer holds.
- **B, kept.** The departure, its one domain, and "which the rule accepts and walk runs" are unchanged. The walk-against-compiled difference is kept.
- **C (F-83, R-609), new paragraph.** Each claim matches its source:
  - "under walk" is R-609's scope.
  - "on an array, a list or a string" matches R-609's claim and notes, and F-83's "as an array's or a list's".
  - "counting back from `b` in steps of `c`" is R-609's claim.
  - "the specification counts from the left end ..., as `l:b:c`" matches `ranges.tex:118-126`, where `l` is the axis's lower bound.
  - `"bd"`, not `"ac"`, matches R-609 and `tests/XXXSubscriptImplicitStridedRange.fss:13`.
  - No workaround is given (P-180).

The other skill pointers to "Traits and objects" stay valid: `interpreter.md:74`, `tests-writing.md:32` and `compiler.md:166`.

## Minor points, not failures

- `sources-mapping.md`, change A, says that `sources.md:1422` is superseded for "the same from an arm, and the typecase workaround". It leaves out that `:1422` also sources "The call on a value of type `X`, and the generic object's limit by reading". A cuts that sentence too. The skill writer should mark that clause superseded as well. The rest of `:1422`, the `typecase` shape itself, stays live.
- `writer-1.log`: the lint did not run on `orientation.md`, because its approval was not given.
