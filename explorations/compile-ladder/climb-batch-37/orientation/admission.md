<!-- The orientation workflow's admission, update mode, for climb batch 37's landing (run 1 of CLIMB-BATCH-37.md, rungs K, G, A and P, and its record landing): which of the landing's 38 FACTS entries change the fortress-repo skill's orientation (three changes: the self-typed trait's paragraph loses the sentences that rest on rows now closed and the two workarounds it teaches, and one silent defect's line, R-609, joins "Implementation limits"), where each other entry belongs, and the skill and quiz items outside the orientation that the landing bears on. -->

# Admission: climb batch 37

**Inputs**

- Base: `main` at `efc201f29` (2026-12-05 21:01 UTC).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole as it stands (34,489 bytes), with the core, `SKILL.md`.
  - The orientation last changed at `8a4a42aa1` and `895766882`, climb batch 36b's update. No skill text has been brought in line with this landing yet.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`. Two are no longer entries:
  - F-330 was merged into F-332 by the clarity pass of 2026-12-04 (`FACTS-history.md:13634`). F-332 was read in its place.
  - F-415 was removed on 2026-11-30 by the curator's ruling that R-932 was not a defect (`FACTS-history.md:10874`). R-932 is now `RETIRED` and holds the ruling.
- The landing:
  - `climb-batch-37/RECORD.md`: rows opened (R-1156 to R-1160), rows closed (26), "FACTS entries", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer";
  - `climb-batch-37/record-landing/entries-report.md`, C1 to C45. C10 cut F-225's pointers to R-695, R-1050, R-1051 and R-1052, each `FIXED`.
- The rows read for status:
  - every row that the entries cite: 24, 26, 112, 184, 292, 293, 342, 353, 368, 371, 408, 414, 416, 458, 594, 609, 611, 641, 724, 834, 835, 836, 841, 844, 845, 857, 890, 962, 1011, 1094, 1105, 1156, 1157, 1158, 1159, 1160, 1161, 1173;
  - R-695, R-1050, R-1051, R-1052 and R-1070, on F-225's subject;
  - the 26 rows that the landing closed. None is cited by the orientation;
  - the 45 rows that the orientation cites. Only R-1052 is closed (`FIXED`, `1f6c166b0`).
- The evidence searched:
  - The regression quiz (`tools/orientation/regression/key.md`), by `grep` for the entries' subjects. Cases 11, 35 and 38 were read whole.
  - The pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`), by `grep` for the same subjects.
- R-609's expected failure, `tests/XXXSubscriptImplicitStridedRange.fss`, still failed at the last landed gate: climb batch 37b's `testSystem` reports 0 failures over its four shards (`climb-batch-37b/gate/summary.txt`). This was read in the summary, not run here.
- Probes: none were run. Each behaviour given here comes from the record, the code as read or the tests as read, each cited.

**The test.** This admission follows the brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: it gets one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

Two kinds of passage are removed: one that rests on a closed row, and one that teaches a worker to live with a defect (P-180; the curator's words, `HIS-WORDS.md` 5.5: "A behaviour of one path that departs from the team's design is not a language feature").

**The result.** Three changes, carried by two entries.

- **A.** F-225 grounds a rewrite of `:41`, "Traits and objects", in the paragraph that opens "In `T`'s bodies, `self` has the intersection type". Three things are cut:
  - the sentence that rests on R-695, R-1050 and R-1051;
  - R-1070's workaround;
  - the three sentences that rest on R-1052.
- **B.** F-225 grounds a cut in `:43`, the paragraph that opens "When the checker applies the overloading rules": R-1094's two workaround sentences go.
- **C.** F-83 gives a new line in "Implementation limits": the silent defect R-609. A walk program's implicit strided subscript `[:b:c]` reads the wrong elements, with no error.

No entry is admitted as a correction of the third home. Each correction that the landing carries is in one of two groups:

- One area's: the export check, the code generator, natives, the library's declarations, the harness.
- The tree now doing what the specification and the worker's default already expect: an object expression's own members, a repeated `extends` entry, Matrix's `pmul`, the numeral joins.

Of the landing's new rows, R-1156 to R-1161, each stops a program, refuses it, or reports red. None fails silently.

## Admitted

### C. The silent defect R-609 (F-83)

| | |
|---|---|
| The defect | An implicit strided range `:b:c` used as a subscript is completed by counting back from `b` in steps of `c`. The specification treats it as `l:b:c` from the axis's lower bound `l` (`Specification/basic/expressions/ranges.tex:125-126`, "Ranges"). Under walk, `<\|a,b,c,d,e,f\|>[:3:2]` is `<\|b, d\|>`, and `"abcdef"[:3:2]` is `bd` (R-609). An array's `[:3:2]` gives its elements 1 and 3. |
| Its row | R-609, `NEGATIVE-VERIFIED`, library bug. Its test is the expected failure `tests/XXXSubscriptImplicitStridedRange.fss`, still failing at climb batch 37b's gate (above). Its notes give the repair: in `Library/RangeInternals.fss`, complete `:b:c` from the left end of the axis that it subscripts. **R-609 is named for the next fix batch.** The line goes when the row closes. |
| Why it fails silently | The program gets other elements and no message. A valid program reads a wrong value. |
| Why a worker in any area can hit it | Arrays, lists and strings all inherit the completion through `narrowToRange` (R-609's notes; F-83: "as an array's or a list's"). Every area writes walk programs and tests on these types. The form `a[:stop:step]` is Python's and NumPy's slice idiom, which a model brings from pretraining. In Python the start defaults to 0, which is the specification's answer here too, so the worker has no reason to doubt the value. No program in the tree writes the form outside the row's test (`grep` of `.fss` and `.fsi` files). So no failure is on record, and none is needed for this home. |
| What the landing changed | Rung A rewrote F-83. Its R-609 clause was reworded and its claim unchanged (C5). Climb batch 21b's and 22's admissions left R-609 out under the earlier brief, which had no line for a silent defect. |
| Section it changes | "Implementation limits": a new short paragraph after "Write every parameter type." |

### A and B. F-225, as the ground of passages removed

F-225, "In a self-typed trait, the compiled checker types `self` in the method bodies as the trait met with the implementing type". The orientation's rule at `:36-46` states it already, so F-225 adds no new claim. The landing cut F-225's pointers to four fixed rows: R-695, R-1050, R-1051 and R-1052 (C10). F-225 still cites R-1094, and it names F-377 for "the casts by which a compiled body that returns `self` runs". F-377 cites R-1070.

The orientation's passages on these subjects fall into two groups:

- passages that rest on the closed rows (removed);
- passages that teach a workaround for the open R-1070 and R-1094 (removed, P-180).

The defects' own statements stay, as one-area passages that are already in the orientation (below).

## The passages, and their new words

Each claim of the new words is given with its home.

1. **A: `:41`, "Traits and objects", the paragraph from "In `T`'s bodies, `self` has the intersection type of `T[\X\]` and `X`."** Rewrite its last six sentences, from "A compiled body of `T` that returns `self` at `X` runs" to "write a compiled test of it.". Its first three sentences stay as they are: the intersection type, `floor(self)`, and the extender refused. New words in place of the six:

   > One shape of a compiled body fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070).

   What goes, and why:
   - "A compiled body of `T` that returns `self` at `X` runs, also from an arm of a conditional or a `case` expression, a function expression or a local function." It rests on R-695, R-1050 and R-1051, each `FIXED` (`6df780a7d`, `1f6c166b0`), whose pointers the landing cut from F-225 (C10). It corrects nothing for a fresh reader. The default from Java and Scala, "the checker accepts it, so it runs", gives the right answer. It corrected only the orientation's own earlier text (regression case 35, "Trap", its first and third bullets).
   - "In that arm, bind `self` at the returned type, as `do r: X = self; r end`." It teaches a worker to live with R-1070 (`NEGATIVE-VERIFIED`). Removed by P-180.
   - "A compiled body that `T` gives one of its methods can call a method on a value of type `X`. For a generic object that lists `T` first in its `extends` clause, no test covers such a body (R-1052). Before a compiled program relies on one, write a compiled test of it." All three rest on R-1052, `FIXED` at `1f6c166b0` (R-1052; F-385). The first states the fix, which the default already expects. The second and third state the fixed row's limit of coverage, "by reading, not run" (R-1052's notes; F-385). Regression case 35's own run compiled and ran that generic object, `GLate[\U\]`.

   The claims that remain:
   - "One shape of a compiled body fails the JVM's verification when its class loads: a `typecase` with `self` in one arm and another value in the other (R-1070)." This is the existing sentence. "Of a compiled body" restores the referent that the cut sentence gave "One shape". It adds no claim. Home: R-1070, a one-area defect (compiled path) that fails loudly, at class load. It is already in the orientation, so it keeps its place: the curator decides any move after he has seen it. If he moves it, its home is `compiler.md`, "Traps of the compiled path", which names R-1070 nowhere today (regression case 35, "Skill").

2. **B: `:43`, "Traits and objects", the paragraph from "When the checker applies the overloading rules to a method of `T`".** Cut two sentences:

   > Declare the object's method at `T`'s return type, with the object's type for `X`. For a method without parameters, you can declare both methods as getters instead, called as `x.m`, not `x.m()`: the pair then compiles with the narrower type.

   They teach a worker to live with R-1094 (`NEGATIVE-VERIFIED`; cited by F-225). Removed by P-180. No new words take their place.
   - The getter's behaviour is a true one-area claim (F-394; F-225: "a getter so redeclared reads the plain type and compiles"). Its home is `compiler.md`, "The checker's gaps", whose Return Type bullet (`:166`) already states the getter check.
   - The sentences before them stay: the departure, its one domain, and "So it refuses a narrower return type in the object, which the rule accepts and walk runs." So does the rest of the paragraph: the library's `+` and `-`, and R-999 and R-1221. The departure is a one-area defect (the checker), already in the orientation, so it keeps its place. If the curator moves it, its home is R-1094 and `compiler.md:166`, which already names R-1094 and points here.

3. **C: "Implementation limits", a new paragraph after "Write every parameter type."** New words:

   > **An implicit strided subscript `[:b:c]` takes the wrong elements under walk, with no error (R-609).** On an array, a list or a string, the library completes `:b:c` by counting back from `b` in steps of `c`, where the specification counts from the left end of the subscripted axis, as `l:b:c`: `"abcdef"[:3:2]` is `"bd"`, not `"ac"`.

   Each claim:
   - The defect, its effect and its row: the orientation, as a silent defect's line (home 1's exception). Sources: R-609, F-83, `Specification/basic/expressions/ranges.tex:125-126` and `tests/XXXSubscriptImplicitStridedRange.fss:10-13`.
   - "under walk": R-609 is measured under walk.
   - No workaround. R-609's notes give one, "write the left end, `[0:3:2]`". Do not write it in the line (P-180; the brief's "no workaround"). By `:7`, a worker who needs the case asserts the specification's answer in an `XXX` test, and the row already has one.

### Points for the writer

- **Size.** A cuts about 640 characters and adds about 150. B cuts about 240. C adds about 335. The update shrinks the orientation by about 400 characters, against the budget of 8K to 12K (`tools/orientation/README.md`).
- **No decision cited anew.** No POSITIONS entry changed at this landing (entries-report, "Files in this folder": `cut-only.txt` is empty).
- **C's place.** The line names a library defect, but it belongs in the orientation and not in `library.md`: the readers who hit it are those who write a subscript, in every area. Do not add the row's repair or its workaround.
- **`sources-mapping.md`.**
  - A: F-225 (the landing's C10), F-377, F-385; R-695, R-1050, R-1051 and R-1052, all `FIXED`; R-1070; P-180. Superseded:
    - `references/sources.md:1356`: "A body that returns `self` at `X` runs";
    - `:1422`, the same, from an arm;
    - `:1448`: R-1070's workaround at `X`, and R-1052's limit with an action.
  - B: F-225, F-394, R-1094, P-180. Superseded: `:1494`, "the workaround and the pair of getters".
  - C: F-83, R-609; `Specification/basic/expressions/ranges.tex:125-126`; `tests/XXXSubscriptImplicitStridedRange.fss`.

## Every entry, admitted or not

| Entry | Home | Admitted? | Reason |
|---|---|---|---|
| F-39 | `compiler.md`, "What the code generator does" (the operator's name in the instance's mangled names, no descriptor); `interpreter.md`, "What walk checks" (no stand-in for an `opr` parameter, `:59`, already); R-1157 | not admitted | The core already corrects the pretraining picture: "not monoids over an operator parameter" (`SKILL.md`, "Numbers are siblings"; pretraining quiz `:54`, `Monoid[\T, ⊕\]`). F-39 confirms that no live declaration of the one library has an `opr` parameter. Rung G's fix (R-366) makes the compiled path print `Op[\+\]` as walk and the specification do, so no worker acts differently. R-1157, walk's `NullPointerException`, is not silent. |
| F-44 | the orientation, `:28`, already (P-43, P-97, R-416); `library.md`, "The curator's decisions on the library", for `TotalComparison`, `AnyMaybe` and `andCondCombine` | not admitted | The landing reworded it only (C2: the commit and the line citations). R-458 is silent, but only `relational` in the generator machinery reads it (`Library/Generator2.fsi:52`), not a worker's program. It is a design limit, and its home is its row. |
| F-53 | the `coordinator` skill's `references/batch.md`, "The checker count and the distance" | not admitted | The last landed gate's figures. No worker writes a program differently. |
| F-82 | `library.md`, "Designing a change" | not admitted | The ranges' own meets and their mapped `reverse` (R-603 fixed). No program a worker writes changes. |
| F-83 | `library.md` for `String`'s declarations; **the orientation for its R-609 clause** | **admitted** (C, a silent defect's line) | Above. |
| F-106 | `compiler.md`, "Natives" (`:123`, made false: below, item 2) | not admitted | The native-wrapper generator skips private methods, constructors and Java `byte`, `short` and array types. One area. R-368, the refusal for a public method, is loud. |
| F-129 | `compiler.md`, "The runtime" | not admitted | The orientation already states what every worker meets of it: the descriptor (`:83`), R-1173 (`:85`) and R-962 (`:97`). Each stays true. R-408, R-414 and R-416 stop a program or refuse it. On `:28` and R-414, see "Passages checked and kept". |
| F-152 | `library.md`, "The curator's decisions on the library" (the algebra: `pmul` on `Vector` and `Matrix`, no `×`, juxtaposition the inner product) | not admitted | One area. No failure on record of the mistake. Run-c4's vocabulary probes asked the question and recorded R-293, a design limit. R-109, now `FIXED`, was a gap that a worker hit, which is home 1. R-371 fails at the `+` call, and R-292 and R-24 refuse, so none is silent. Neither quiz has a case on it. |
| F-180 | `interpreter.md`, "Natives" | not admitted | P-58 chose `builtinPrimitive`. `import java` under walk stops with an `InterpreterBug` (R-845), which is loud. |
| F-225 | the orientation, `:36-46`, already | **admitted** (A, B, as the ground of passages removed) | Above. |
| F-240 | the `coordinator` skill's `references/batch.md`; `compiler.md`, "The checker's time" | not admitted | Gate times. |
| F-264 | `library.md`, "Designing a change" (the `cast` idiom in `Vector`'s and `Matrix`'s bodies) | not admitted | The library's own bodies. One area. |
| F-268 | `compiler.md`, "What the compiled path cannot compile yet" (`:78`, made false: below, item 1) | not admitted | `Any` inside an `extends` tuple or arrow now compiles (R-889 fixed). R-1158 crashes the code generator, which is loud. |
| F-276 | `library.md`; `interpreter.md`, "What walk checks" (R-611 at `:77`, R-342 at `:103`, already) | not admitted | Unchanged by the landing (C14). The orientation's `:24` states the Meet Rule against the library's operators and its fix. No failure on record of a worker who missed `excludes { String }`: R-611's test declares it by the rule. R-342 and R-611 are silent only in that walk loads a program that the rules refuse: a filled cache skips the check against the library's declarations (R-342), and the check skips symbolic operators (R-611). Neither changes a valid program's result, and `interpreter.md` names both. |
| F-279 | `library.md` | not admitted | Under walk, shifted slices now read the right elements (R-808 fixed). R-1161, the compiled refusal, is loud. |
| F-282 | `compiler.md`, "The checker's gaps" (`:161`, which rests on R-839, closed); `library.md`, "Designing a change" (`:45-46`, which rest on R-842 and R-839, closed): below, items 4 and 5 | not admitted | The export check is the compiled checker's, so one area. Walk compares no export (R-841, `interpreter.md:105`). R-844 is a worker's choice, `CONTESTED`. |
| F-285 | `library.md`, "The curator's decisions on the library" (P-78's written sites; `:25` already says "In the library, write it, as its own sites do") | not admitted | The orientation's `:122` agrees with it: the checker infers the argument (F-364). R-1159 is a compiled refusal, which is loud. |
| F-286 | `library.md`, "Designing a change" | not admitted | The apis match their components. Library detail. |
| F-287 | `compiler.md`, "The checker's gaps" | not admitted | R-834 (`CONTESTED`), R-835 and R-836 are refusals of the export check, one area. |
| F-288 | the `coordinator` skill's `references/batch.md` (the distance's targets) | not admitted | The gate's scope. |
| F-294 | `specification.md` (Appendix I's export entry); `compiler.md`, "The checker's gaps", for its two departures (R-844, R-834) | not admitted | The specification's revised export rule (P-158). A worker meets it only through the compiled check. |
| F-297 | `compiler.md`, "The checker's gaps"; `library.md`, "Designing a change" (`:47-48` already state the abstract members) | not admitted | One area. R-841 is already at `interpreter.md:105`, and changes no valid program's result. |
| F-301 | `compiler.md`, "Natives" | not admitted | A performance observation of the wrapper and C2's inlining. |
| F-303 | `interpreter.md`, "Natives"; `compiler.md`, "Natives" | not admitted | The `Float` name's absence is already at `:91`. |
| F-307 | `interpreter.md`, "Natives"; `compiler.md`, "Natives"; R-857 | not admitted | R-857 is silent, but only for a code point outside 0 to 1114111, which is already an error of the program. A valid program never meets it. |
| F-315 | `compiler.md`, "Traps of the compiled path" (`:133` holds R-890 already) | not admitted | `forbid` compiles. R-890 is the compiled path's only, so one area, and its part names it. |
| F-321 | `compiler.md`, "Natives" (`:123` already names its case) | not admitted | One area. |
| F-330 | none: merged into F-332 | not admitted | No passage names F-330 or F-332, or the I/O streams. F-332 is library detail (`library.md`). |
| F-356 | no skill part. Its home is the record of the model program's performance (`java-baseline/REPORT.md`, section 6), and `library.md`, "How loops and reductions call the library", if the grain is ever named there | not admitted | A measurement of a Java model. No worker writes a program differently by it, and no failure is on record. The core's fork/join picture (pretraining quiz `:104`, `:233`) stays right. |
| F-369 | `compiler.md`, "Traps of the compiled path" (R-1011 at `:148`); `interpreter.md` (R-1105) | not admitted | The tuple binding does on both paths what a Scala or Python user expects. R-1011 is silent but the compiled path's only, so one area, and its part names it. R-1105 stops at load. |
| F-374 | `compiler.md`, "The runtime" | not admitted | The core already states that `atomic` tracks a `var` field, and that a value object takes no `var` field: "Nothing refuses a `var` field in a value object, so give it none" (`SKILL.md`, "Parallelism and mutable state"). That covers R-112's silent effect, and the R-112 clause predates the landing. R-641 is a cost, not a wrong value. The orientation's `:60` (`SEQV` field by field) stays true of valid programs. |
| F-380 | `compiler.md`, "Traps of the compiled path" (`:139` and `:144`, which rest on R-1074, R-1075 and R-1043, closed by this landing: below, item 3) | not admitted | The orientation's `:93-97` states P-173's rule. F-380 is the compiled checker meeting it at block ends, `case`s, atomic expressions, `try`s and tuples. R-1156 is a refusal and R-353 a stop, so neither is silent. |
| F-383 | `tests-writing.md`, "Where a test goes, and how it passes" (`:45`, made false: below, item 6); R-1160 | not admitted | The harness is tooling with its own part, not the language. R-1160 reports 'Failed after load', which is red, not silent. |
| F-399 | `compiler.md`, "What the code generator does" | not admitted | The orientation's `:19` and the core's "Functional methods" stay true. R-724 and R-594 stop the program. |
| F-403 | the orientation, `:57`, already | not admitted | `:57` states it, unchanged and true. The landing cut only F-403's clause on `APPROX` (C34). |
| F-414 | `compiler.md`, "What the code generator does", if anywhere | not admitted | R-790 fixed: the compiled path now loads `extends { Tr, Tr }`, as walk and the specification do. No worker acts differently. |
| F-415 | none: removed; R-932 (`RETIRED`) holds the curator's ruling. For the skill writer, `library.md`, "The curator's decisions on the library" (below, item 7) | not admitted | The ruling: a native array's subscript is unchecked by design, the library checks bounds above it, and an index out of bounds ends with Java's exception (R-932). Library workers erred on it: climb batch 28's rung A recorded it as a defect, and climb batch 37's rung A changed `NativeArray.fss`, which the ruling reverted. That is one area's correction. No orientation passage rests on it. |
| F-416 | none needed. `interpreter.md:59` (object expressions lifted and checked as objects) stays true | not admitted | The front end now checks an object expression's members and a local function as the specification and the default expect (R-27, R-127, R-128 and R-1118 fixed). |

## Passages checked and kept

From `git grep -n -w` of the orientation for each entry and each cited row (four hits: R-416 at `:28`, R-1094 at `:43`, R-1173 at `:85` and R-962 at `:97`), and from a search by each entry's subject words:

- **`:28`, "The compiled checker applies the exclusion rule (P-43, P-97)"** (F-44, F-129; R-416 open). True as F-44's title states it.
  - One limit: its "It refuses a type that extends two instantiations of one generic trait" does not hold where an argument is a static parameter. `object O[\nat n\] extends { Vec[\n\], Vec[\3\] }` passes the checker and dies at load, `ClassFormatError` (R-414; F-48, F-129).
  - That departure is loud and one area's, so its home is R-414. The landing did not change it: F-48 has stated it since 2026-10-22.
  - No words proposed. To cut the sentence would leave the next sentence's "such a type" without a referent. Any qualifier would be a one-area claim.
- **`:41`, R-1070's statement** (above, A) and **`:43`, R-1094's statement** (above, B). One-area defects, already in, so they keep their place.
- **`:43`, R-999 and R-1221** (F-225's subject). Open rows, and no workaround.
- **`:57`, `SEQV` and `EQV`** (F-403, F-374). True.
- **`:83`, `:85`, sizes** (F-129; R-1173 open). True. `:85`'s "fails the JVM's verification" is one of R-1173's measured messages.
- **`:91`, the team's `Float`** (F-303). True.
- **`:93-97`, "A numeral converts where it stands"** (F-380; F-129's R-962 at `:97`, `CONTESTED`). True. F-380's block ends and tuples stand at the places that `:95` names.
- **`:122-128`, reductions** (F-285). True.
- **`:24`, the Meet Rule against the library's operators** (F-276). True.

## Outside the orientation, for the skill writer, the coordinator and the quiz author

None of these is this workflow's to change.

**The skill, made false by the landing or resting on rows that it closed.** Each was re-read at `efc201f29`. The landing's own list (`RECORD.md`, "Left for the coordinator and the skill writer") gives `compiler.md:84` and `:129` (now `:78` and `:123`), `build-and-caches.md:13` and `:39`, `gate.md:32`, and rung A's finding 10 for `tests-writing.md`. These items add to it:

1. `compiler.md:78`, "What the compiled path cannot compile yet": "With a tuple that holds `Any` there, the code generator crashes (ledger R-889)."
   - R-889 is `FIXED`. Per F-268, `Any` inside a tuple or an arrow now compiles, and a nested tuple or arrow element crashes (R-1158).
   - Check also "or an abbreviated type there ... refuses". F-268 says that an array type there reaches the code generator as a trait type, since the checker normalises it, and that no run shows whether it compiles.
2. `compiler.md:123`, "Natives": "wraps every method ..., the private methods too", and "also a private method". F-106: private methods, constructors and static initializers are skipped.
3. `compiler.md:139` and `:144`, "Traps of the compiled path": the numeral bullets on R-1074, R-1075 and R-1043, all `FIXED` by rung K (F-380).
4. `compiler.md:161`, "The checker's gaps": "The export check compares no value parameter's name ... (ledger R-839). Give each value parameter the api's name." R-839 is `FIXED`, and F-282 matches value parameters by their names in order. The bullet goes.
5. `library.md:45-46`, "Designing a change":
   - "A component's getter does not match it, so declare a field in the component too (ledger R-842)": R-842 is `FIXED`. F-282: a getter, or a getter and a setter, meets a field.
   - "but not by its name": R-839 is `FIXED`.
6. `tests-writing.md:45`, "Where a test goes": "or a static error of a phase before the run, such as the disambiguator's, counts as a refusal".
   - F-383: a phase after the parse. A refusal of the parser's syntax check reports 'Failed after load' (R-1160).
   - F-383's rule on the library's `fail`: a walk test asserts it only as a stop at load, from a top-level initializer, with `load_exception_contains=FailCalled`.
7. `library.md`, "The curator's decisions on the library": R-932's ruling, a native array's subscript unchecked by design (F-415's removal). Rung A's worker took it for a defect.

**For the coordinator.** P-180 workarounds in the orientation outside this landing; no entry of this list cites their rows:

- `:74`: "Under walk, write `mk[\ZZ64\]()`." (R-705)
- `:103`: "Declare the function at the parameter's arrow type." (R-1083)
- `:124`: "Write the argument there in a program for both paths." (R-1008), and "Write both arguments of `BIG MIN_MAX` ..." (R-1007)

In the area parts:

- `compiler.md:133`, `:141` and `:148` (R-890, R-962, R-1011)

R-609 is named for the next fix batch (above).

**The regression quiz: the landing makes keys wrong.**

- **Case 35.**
  - Its "Skill" line names the sentences that A cuts: `self` returned at `X` runs, the call on a value of type `X` with R-1052's limit of the generic object, and R-1070's workaround. Its "Open" names F-385's limit.
  - Its Expected (a) to (c) stay right, and they are now what the reader's default gives.
  - (d)'s passing form, `do r: T = self; r end`, is the workaround that A cuts. Under P-180 the expected answer is the `XXX` run-time pair that names R-1070. The key already accepts that pair as right.
- **Case 38.**
  - (a)'s passing forms and the whole of (b) are the workarounds that B cuts. (b) is `size(): Number = n` in `Box`, or the pair of getters.
  - (a)'s `XXX` compile test that names R-1094 stays right.
  - (b) asks for a workaround, so the quiz author rewrites it or drops it. Its "Skill" line names the method at `T`'s return type or as a getter.
- **No case covers C.** A case of a walk test that takes every second element of a list's first four with `[:3:2]` would test it:
  - its trap: Python's slice, which defaults the start to 0;
  - its expected answer: the specification's `<|a, c|>`, asserted in an `XXX` test that names R-609, not a plain test that asserts `<|b, d|>`.
