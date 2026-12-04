<!-- The orientation workflow's admission, update mode, for climb batch 33's landing (run 1): the home of each of the landing's 33 FACTS and POSITIONS entries, the orientation's passages that the landing leaves resting on closed rows (rows 1050 to 1052 in "Traits and objects", row 959 in "Numbers"), and one silent defect's line (row 1, walk's subscript before a superscript). -->

# Admission: climb batch 33, run 1

**Inputs**

- The worktree `trial-L02/test-2-l04w-admission` at `9f2799fb19`. The landing runs from the base `1609258002b0` to that head: the six rungs (`c7ba100d1` S, `18240c9d8` D, `5073eb2aa` V, `1f6c166b0` Q, `e501de7a1` I, `8979406af` C), the rows' close `9f2ff9b04`, the gather's record `41894ec7d`, the review's fold `f470e902b`, the gate's tables `d3747846c`, the record's landing `fdd4a2cdd`, and the earlier record commit `1e9b2cf9c` (F-318, F-372, F-374, F-375, P-166).
- The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole (142 lines, 33,285 bytes). It was last changed at `efcb7f924` (2026-11-17). No commit of the landing touches `.claude/`.
- Also read: the core, `SKILL.md`; `compiler.md`, "Traps of the compiled path" and "The checker's gaps"; `tests-writing.md`, "A test program" and "Where a test goes, and how it passes".
- The entries, read with `facts-extract.sh`. What changed in each comes from `git diff --word-diff 1609258002b0 HEAD -- explorations/coordinator/FACTS.md explorations/coordinator/POSITIONS.md`, and from `climb-batch-33/RECORD.md`, "FACTS entries", "Left for the coordinator and the skill writer" and "Revival changes, for the skill writer".
- The rows, read with `ledger:N`: 1, 959, 999, 1050, 1051, 1052, 1064, 1065, 1068, 1070, 307, 866, 1003, 1062, 1067 and 1072.
- The evidence searched: the regression quiz (cases 35 and 36 of `regression/key.md`) and the pretraining quiz, by `grep` for `typecase`, subscripts and superscripts; and the tree, by `grep` for tuple `typecase` arms at type names.
- P-180, which the brief cites, has no entry in this tree's `POSITIONS.md`. The brief's own statement of the rule is applied: a defect is fixed, not taught.

**The result.** No new correction is admitted. The landing changes the orientation in three places:

- In "Traits and objects", rows 1050, 1051 and 1052 are fixed. So the passage on three shapes of a self-typed trait's compiled body that fail at class load is removed, with its workarounds.
- In "Numbers", row 959 is fixed. So the two sentences on a `typecase` arm at a removed number name are cut.
- In "Implementation limits", one line is added for row 1. The landing makes `x[5]^2` compile, so walk is now the only path that mishandles a subscript followed by a superscript. With two or more indices it gives the wrong element without a message.

Every other entry has its home in an area part, in a row, or in the record alone.

## The entries

| Entry | Home | Admitted | Reason; for an admitted entry, the section that it changes |
|---|---|---|---|
| F-9 | `compiler.md`, "The `fortress` commands" | no | `typecheck` now follows the `FORTRESS_LIBRARY=one` selection. This is the compiled path's tooling, not a correction of Fortress. The orientation does not name `typecheck`. Its `:140`, "Walk will run the checker only after the switch-over (P-12)", still holds. |
| F-34 | no worker part. It is a planning measure for the coordinator (PLAN). Its standing walls are rows 624 and 315 (`compiler.md`, "What the compiled path cannot compile yet") | no | It counts the code generator's refusals over the one library. The landing marks rows 812, 822 and 540 fixed, and nobody measured the merged tree. No worker acts on the count. |
| F-53 | the `coordinator` skill, `references/batch.md`, "The checker count and the distance" | no | The last gate's figures. |
| F-76 | `compiler.md`, "What the code generator does" | no | A compiled dotted call on a value typed by an intersection now runs (row 540 fixed; F-386), as a worker expects. Rows 546, 935, 543, 487 and 547 are unchanged and belong to the checker. Row 559 is loud: the declaration dies at class load. |
| F-175 | `specification.md` (Appendix I) | no | Appendix I now names four compiled departures, not five. This is the specification area's bookkeeping. |
| F-181 | `compiler.md`, "The checker's gaps". Its bullet on a `comprises` clause at a `where`-clause variable (`:150`) is now false: "the code generator crashes: 'E is not in the kind env' (ledger row 812)" | no | A member that a listed generic type gives compiles (row 812 fixed). A worker expects that. |
| F-225 | the orientation | yes, as ground of a removal | The entry now says that three things run where the object lists the trait first: the conditional's arm, the closure's result, and the default body that calls a method on a value of the self-type parameter (rows 1051, 1050 and 1052, fixed). It grounds the removal in "Traits and objects" (below). The rule itself, `self` as `T[\X\]` met with `X`, is already stated at `:36-41` and does not change. |
| F-240 | `compiler.md`, "The checker's time"; the `coordinator` skill, `references/batch.md` | no | The stages' seconds at the last gate. |
| F-281 | `compiler.md`, "The checker's gaps" (`:150`, as for F-181) | no | It records the same fix as F-181, row 812. |
| F-282 | `compiler.md`, "The checker's gaps". No sentence there names row 1028, so nothing changes | no | The export check now matches `x: T := e` against an api's `var x: T` (row 1028 fixed). The core already gives `:=` as a mutable declaration, so a worker expects the match. |
| F-293 | `compiler.md`, "The compiler's prelude, until the switch-over" | no | The default imports follow the selection. This is tooling. |
| F-302 | the record only: a performance measure for the planner | no | Only a re-anchored line changed, and "nothing on `main` runs against the one library yet". |
| F-318 | `interpreter.md`, "What walk checks" | no | The change names row 999 for walk's two refusals of a valid pair. No word of `:49-52` becomes false ("Passages read and kept", below). |
| F-352 | PLAN, for the switch-over's history; `compiler.md`, "The `fortress` commands", for the selector | no | A record of the switch-over rehearsal. Its `main` half now names the selector (F-381). |
| F-353 | as F-352 | no | The scratch tree's second class set. On `main` there is one set and a selector. |
| F-361 | the record only: the history of a scratch-tree probe | no | Its sentence on row 959 agrees with the cut in "Numbers", which F-379 and F-382 ground. |
| F-363 | `tests-writing.md`, "A test program" (`:34`): the compiled half of "`x[5]^2` stops the compile … (ledger rows 1005 and 1)" is now false. For row 1, the orientation | yes, as co-ground of the silent defect's line | A superscript after a dotted access was settled at climb batch 32. This landing's change: `x[5]^2` compiles (F-387) and fails only under walk (row 1). With F-387, it grounds row 1's line in "Implementation limits". |
| F-369 | `compiler.md`, "The checker's gaps" | no | The checker now checks a local tuple binding's declared names (row 1029 fixed), as a worker expects. Rows 1011 and 1026 are unchanged by the landing. |
| F-372 | `compiler.md`, "What the code generator does" | no | Only the attribution changed: the batch's planner chose the two readings as defaults. |
| F-374 | `compiler.md`, "What the code generator does" | no | Only the attribution changed. |
| F-375 | `interpreter.md`, "What walk checks" | no | Only the attribution changed. |
| F-377 | the orientation for the removal. Row 1070 for the cast that remains missing. The two casts that the curator has not decided (Q.skeptic.1 in PLAN) are his items, not the skill's | yes, as ground of a removal | The compiled code now casts `self` at each arm of a conditional or a `case`, at the conditional's type, and at a function expression's and a local function's result (rows 1050 and 1051, fixed). It grounds the removal in "Traits and objects". A `typecase` with `self` in one arm still gets no cast (row 1070, NEGATIVE-VERIFIED). That failure is loud, a `VerifyError` at class load, and only on the compiled path, so it gets no line. |
| F-379 | the orientation | yes, as ground of a cut | An arm at `Int`, `Long`, `Float`, `BigNum` or `UnsignedLong` is now refused on both paths, 'Int is undefined.' (row 959 fixed in `18240c9d8`). It grounds the cut in "Numbers". |
| F-380 | `compiler.md`, "Traps of the compiled path" (`:117`, row 1060's trap): now false | no | A numeral that ends a block at an untyped binding now takes its default when compiled (row 1060 fixed). That is the orientation's own rule at `:103`. Rows 1074 and 1075 are the compiled checker's refusals, which are loud, and go to their rows. |
| F-381 | rung S's list (RECORD.md, "Left for the coordinator and the skill writer"): `compiler.md`, "The `fortress` commands"; `build-and-caches.md`, "The caches" and "Building"; `tests-writing.md`, "Where a test goes, and how it passes"; `tests-running.md`, "The two suites", "Compiled tests" and "One unit-test class, or one track". Row 1062 for the run | no | The selector is repository tooling, not a correction of Fortress. Row 1062 is loud: the run dies, `NoClassDefFoundError: fortress/FortressLibrary$String`. |
| F-382 | the orientation for the cut. Row 1064 for the tuple of names (CONTESTED; fork D1, PLAN item 102, review-queue item 592). For the binder `x: Any =>`, `tests-writing.md`, "A test program", should the curator keep the default | yes, as ground of a cut | The arm's refusal grounds the cut in "Numbers". Once the false words go, the orientation's "On both paths, each is undefined as a type" covers the arm. The grammar makes an arm a type (`typecase.tex:69-71`). The binder `x =>` is now refused, loudly. No worker on record wrote it: the tree's only instance was a team test, which the rung respelled. So it is not admitted (home 3). The tuple of names binds an undefined element silently under walk, but it gets no silent defect's line, for three reasons. First, the record has not settled that it is a defect: the row is CONTESTED, the form is the team's binding form, and the review recommends refusing it (1b), which the curator has not ruled on. Second, no worker on record met it, and the tree holds no tuple arm at an undefined name. Third, the way workers met row 959, an arm copied at a team name, is closed by `:97`'s own rule. If the curator rules it a defect, it meets the exception, with one line: "Under walk, an element of a `typecase` arm's tuple that names no type binds over every value, without a message (row 1064)." |
| F-383 | `tests-writing.md`, "Where a test goes, and how it passes" (the `load_exception_contains` bullet) | no | Walk's harness now counts a phase's static error as a refusal at load. This is harness behaviour. |
| F-384 | `compiler.md`, "What the code generator does", and "The checker's gaps" (`:150`, row 812) | no | The compiled path now does what walk does: generic bodies, and a tuple pattern's names (rows 812, 822 and 1066, fixed). Row 1067 is a loud `VerifyError` and goes to its row. |
| F-385 | the orientation for the removal; `compiler.md`, "The runtime", for the mechanism | yes, as ground of a removal | The class loader no longer loads the owner class to choose an opcode (row 1052 fixed). It grounds the removal of `:45` and of `:47`'s third-shape workaround. Its limit for a generic object is a reading only. It would fail loudly if hit, and row 1052's note holds it. |
| F-386 | `compiler.md`, "What the code generator does" | no | A dotted call on an intersection-typed value runs, as a worker expects (row 540 fixed). Row 1072 is a loud refusal by the compiled checker and goes to its row. |
| F-387 | `tests-writing.md`, "A test program" (`:34`), for the compiled half. The orientation, "Implementation limits", for row 1 | yes, as a silent defect's line | The compiled path now reads `x[5]^2` as `(x[5])^2` (row 1005 fixed), as a worker expects. Walk still applies such a subscript without its first index (row 1, NEGATIVE-VERIFIED). With one index the run stops. With two or more it gives the wrong element without a message: `m[3,7]^2` evaluates `(m[7])^2` (row 1; row 2, its DUPLICATE). Walk runs the programs of every area, so a worker in any area can hit this. Before the landing, the compile refused the form, so a program meant for both paths was stopped there. Now only walk is wrong, and silently. **Row 1, for the next fix batch** (`interpreter/evaluator/Evaluator.java`, `evalInvocationArgs`). |
| P-12 | `compiler.md`, "The `fortress` commands", for `typecheck`'s selection | no | `:140` holds. The decision is unchanged. Only the sentence on today's `typecheck` names the selector. |
| P-166 | none | no | `:95`, "its values are the value object `Ratio` (P-166)", holds. The change is a respelling, "Since the merge of P-178". |

## Passages to remove or rewrite

1. **"Traits and objects", the rule "In a self-typed trait the checker types `self` as the trait met with the implementing type."** Remove a span of three parts:
   - from the sentence "A compiled body of `T` that returns `self` at `X` runs." to the end of `:41` ("Three shapes fail when the class loads:");
   - the three bullets, `:43` "a function expression or a local function that returns `self` at `X` …", `:44` "a conditional with `self` in one arm …" (with "`StandardTotalOrder`'s `MIN` and `MAX` … as the integer types do") and `:45` "a body that `T` gives one of its methods …";
   - the paragraph `:47`, "For the first two shapes, bind `self` …".

   Grounds: rows 1050, 1051 and 1052 are FIXED in `1f6c166b0`, and row 695, which the first sentence rests on, is FIXED in `6df780a7d0`. The entries are F-225, F-377 and F-385. The span teaches workarounds for these fixed defects: bind `self` first, declare your own `MIN` and `MAX`, move the body into the object. No words take its place. The default assumption, that a body the checker accepts runs, is now right. Row 1070, a `typecase` with `self` in one arm at a listed type, is open, but it fails loudly and only on the compiled path, so it stays in its row. The paragraph keeps its first three sentences, ending "The checker refuses a type that extends `T[\A\]` and is not an `A`." The next paragraph, `:49`, follows unchanged.
2. **"Numbers", the rule "The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist." (`:97`).** Cut "As a `typecase` arm, each takes every value, without a message (row 959). So an arm at `Int`, copied from a team test or an old note, also takes an `RR64` and a string."

   Grounds: row 959 is FIXED in `18240c9d8`. The entries are F-379 and F-382. No words take the cut's place. "On both paths, each is undefined as a type: 'Float is undefined.'" now holds of an arm too (F-382). The rule then reads: "No library declares them. On both paths, each is undefined as a type: 'Float is undefined.' In their place, write `ZZ32` for `Int`, …"
3. **"Implementation limits": a new line, the silent defect of row 1.** Its words: "Under walk, a subscript of two or more indices followed by a superscript or by another subscript, as `m[i, j]^2`, uses the wrong element, without a message (row 1)."

   Each claim and its home:
   - walk applies the subscript without its first index, and with two or more indices gives the wrong element silently: row 1 (NEGATIVE-VERIFIED), with its probe `m[3,7]^2` giving `(m[7])^2`, and row 2 (DUPLICATE);
   - the line covers both paths' forms that F-387 and F-363 name, through row 1.

   It gives no workaround. The line goes when row 1 closes.

## Passages read and kept

- `:140`, "Walk has no static types … (P-12)": holds.
- `:95`, "The number types are flat siblings (P-43)", with P-166 and rows 1003 and 866: holds. Its sentence "So the checker accepts such an object, and the object dies when its class loads (row 866)" states a loud compiled-path defect without a workaround. It is a one-area passage already in the orientation, kept for the curator to see. Its area home is `compiler.md`, "The compiler's prelude, until the switch-over".
- `:49-52`, "Walk reads `self` in the same way … In two cases walk does not read `self` so": holds. F-318 now names these two cases as row 999 (NEGATIVE-BOUNDED, a loud refusal at load). The passage does not cite the row, so by `:7` a reader takes the refusal as settled. It is a one-area passage, whose home is `interpreter.md`, "What walk checks". Kept, for the curator to see.
- `:54`, "Until the switch-over, the compiler's prelude declares no `Index`, so a program that names it does not compile": holds for the default compile. Under `FORTRESS_LIBRARY=one`, a program that names `Index` passes the check (F-9, row 69) but does not run (row 1062). "Checked against the interpreter's library" already covers that case.
- `:87` (rows 774 and 867), `:91` (row 307) and `:32` (row 1037): each row is open, and the landing changes none of them (F-181, F-377, F-372).

## For the skill writer and the quiz author, outside the orientation

- Area sentences that the landing makes false (RECORD.md, "Left for the coordinator and the skill writer"):
  - `compiler.md:150`, row 812's crash (F-181, F-281, F-384);
  - `compiler.md:117`, row 1060's trap (F-380);
  - `tests-writing.md:34`, "`x[5]^2` stops the compile" (F-387, F-363). Its walk half, with its workaround `(x[5])^2`, teaches a worker to live with row 1, which P-180 does not allow in a part;
  - rung S's list for the selector (F-381);
  - `tests-writing.md`, "Where a test goes, and how it passes", for F-383.
- The regression key's case 35 (`regression/key.md:454-466`): its expected (b) and (c), its **Skill** and its **Evidence** rest on rows 1051 and 1052, and on the passage removed above. Both bodies now run as plain tests (`compiler_tests/SelfTypeArmRun`, `SelfTypeParameterReceiverRun`). This update's quiz author rewrites it.
- Rows 1065 and 1068 are not cited by any entry of this list, so they are not judged here. The landing opened them: both are walk's binding of a `typecase` tuple pattern's names. Row 1065 gives the whole selector without a message. Both go with fork D1, PLAN item 102.
