<!-- The assessor's settlements for the re-sort chunk "classes" (30 entries of FACTS), read at HEAD a8e937ab8 (FACTS last changed at c9f1537c2): for each entry its six marks, each settlement with its source, each failing check with its quoted passage, each difference between the map and the rules of tools/record-clarity/resort.md, and its disposition. Nothing was run; every settlement is a bounded read. -->

# The chunk "classes": the assessment

Marks per entry, in the order scope, present meaning, evidence, comprehension, ownership, consistency: P pass, F fail, U unresolved. A check that passes has no line of its own. "Map" is the sorting map's line in `plan.md`; "rule" is `tools/record-clarity/resort.md`.

Counts: keep 2 (F-233, F-389); reword 13; reorganize 15; investigate 0. Every entry but F-233 and F-389 goes to rewrite.

## Settlements of the chunk's open points

1. **F-39, "nine test files declare one".** False today. A strict grep for an `opr` static parameter inside `[\ ... \]` (`grep -rlE '\[\\[^]]*\bopr\b'`), read file by file, finds 12 files: `compiler_tests/` 6 (`Compiled10.m.fss`, `ExportOprStaticArg.fsi`, `ExportOprStaticArg.fss`, `OpParam3.fss`, `OpParam4.fss`, `OprParamOnlyObjectCompiled.fss`), `other_compiler_tests/` 3 (`OprPa1`, `OprPa2`, `OprPa3`), `tests/` 3 (`XXXOprParamMethodWalk`, `XXXextendOprParam2`, `conditionalExtension`). Four of them came on 2026-11-30 (`OprParamOnlyObjectCompiled` and `XXXOprParamMethodWalk` in `e0b8983db`, the two `ExportOprStaticArg` files in `bdee2a4c6`). The library claim holds: `Library/FortressLibrary.fss`'s `Monoid` sits inside `(*************` and both `embiggen[\T,opr OP\]` declarations (`.fss`, `.fsi`) inside `(* ... *)`; the other hits are under `Library/incomplete/`. The count is a number that each landing of a test can change: state "a dozen", or cut it; no decision turns on the exact number.
2. **F-267, does the checker still refuse?** By reading, yes; not observed since. `AbstractMethodChecker.checkObjectDeclaration` matches an inherited abstract method to a concrete one by `meth2.name == meth.name`, and `STypesUtil.gatherMethods` keys each inherited method by its declared name; `StaticTypeReplacer` substitutes static arguments into types (`forOpArg`), not into a method's name. The checker file is unchanged since `59b1d0a4d` (2026-10-14); the probes ran on 2026-09-26 (`853308689`), before `2d22d3a35` and `59b1d0a4d`, which changed what is gathered but not the name match. The probes `OprSingle` and `OprInstancesOplus` were never tracked. No ledger row holds it (`ledger-find`, and grep for `no concrete implementation`, `OprSingle`); the judgement's candidate row 3 (`reviews/spec-refused-examples-judgement.md`, section 9) was never entered. The check runs on object declarations and object expressions only (`check()` takes `ObjectTraitIndex`), so what it refuses is an object below the trait instance, not a subtrait.
3. **F-320, claim 5 (F-34's measure on `dbf4825e0`).** The report holds it (`rung-codegen-local-functions/REPORT.md`, section 5: before, '9 Can't compile LetFn [FortressLibrary 7, RangeInternals 2]'). F-34 now holds the current value, 0 refused of the fourteen components. The claim is a superseded measurement of one day: a reader who needs to know whether the library's local functions emit decides by F-34. Removable by the test of "What stays"; its words stay in the history.
4. **F-391, `CodeGen.hasBodyInItsTrait`.** Present (`CodeGen.java`, the private method with its comment "Whether the trait that declares the method fnl holds a body for it"), called from `emitBodyGivenBy` and the assumed-receiver path. The claim holds by reading.
5. **F-393, the rehearsal patch and R-1078.** `compile-ladder/plan-34/probes/rehearsal-34.patch` exists. R-1078 is `FIXED` (399 characters, "fixed" in its notes). The entry's "less its stand-in for R-1078" describes a scratch run's setup, history; cut the number with the sentence, or say that the stand-in is a fixed row's.
6. **F-409, claim 6 (no row).** No row holds it (grep for "descriptor" with "instance", "twice", "equal"). Its source is a limit that the worker and the skeptic named, not a failure observed: `rung-one-library-run-walls/SKEPTIC.md`, "The failure-mode question": "Two held methods whose descriptors differ in a template and agree only at an instance are still not seen (the worker's own limit)". The specification asks for the case (`traits.tex`, "Method Declarations"; a valid program whose two declarations meet at an instance should load), so by the rule it is a defect, filed. With no program in the tree that shows it, the new row's status can only be `CONTESTED` (reproducer `none`); the writer may instead keep it as an unmeasured limit and say so in `proposals.md`. Either way the entry keeps "not caught" as a bare verdict.
7. **Rows that no other entry names** (F-181 claims 2, 6, 8, 13; F-325 claims 6 to 8; F-368 claims 6 to 9; F-392 claim 3; F-394 claims 5 and 7). Each row named holds what leaves the entry, read whole:
   - R-701 holds the refusal, its message and walk's `CallerViolation` (so F-181's sentence "Walk checks a function's `requires` clause and raises `CallerViolation`" restates the row). R-701 ends "F-181." and so must be rewritten without it.
   - R-867 holds the `NoClassDefFoundError` of a `where`-clause variable's call. R-50: see point 10.
   - R-818 holds the functional-method and dotted forms in its claim and the assumed receiver, dotted argument and functional-method dispatch in its notes, with the message; R-1216 the generic declaration below the resolved one, with its message; R-1217 the generic method and overloaded generic function, with both messages. R-919 and R-922 hold walk's two defects. F-325's "a binding takes a tuple under one apart into its plain elements (`tests/AsIfTupleWalk.fss`)" is no defect: the test asserts it as the specification's reading ("An assumption on a tuple is the tuple, which a binding takes apart"). It stays as a property; the map's claim 8 groups it with the defects.
   - R-49's claim speaks of an untyped binding in a block and a literal in argument position; F-368's "An untyped top-level literal stays a paste" is the report's (`rung-toplevel-array-literal/REPORT.md`, points 2 and 91: "bound as its paste ... Not repaired (R-49; fork B1)"). Consistent, with different scopes. R-1025 holds the assigned literal.
   - R-1093's notes hold the code generator's half ("`CodeGen.typeVariableMethodOwner` reads only bounds that are trait types").
   - R-375 holds 'Can't compile ObjectExpr'; R-1095 holds `Sparse`'s widening getters and `PureList`'s unmeasured forms.
8. **F-363, claim 9 (a selector after a superscript).** A row holds it: R-1114, `NEGATIVE-VERIFIED`, implementation gap (parser), "a selector after a superscript, `B.data^T.v` ..., is a bare `Syntax Error` on both paths, though the specification left-associates a tight juxtaposition that holds a dot", with the workaround `(B.data^T).v`. The specification asks for the form: `appendices/grammars/concrete-syntax.tex`, `PrimaryItem` takes `Primary . Id` where `Primary` may be `Primary ExponentOp`; `basic/operators/juxtameaning.tex`, "A tight juxtaposition is always left-associated if it contains any dot". No FACTS entry names R-1114 today. The entry's sentence becomes a bare verdict with R-1114.
9. **F-416, claims 1 and 2: does a `dim` belong with F-182?** No. F-182's declarations are those that both paths refuse in the index builder; the index builder builds a `DimDecl` (`IndexBuilder.scala`, `case d:DimDecl => buildDimension`), walk loads `dim Length` and runs (`tests/DimWithoutDefaultWalk.fss`), and only the compiled checker refuses it, in `checkMisc`'s default case (R-26's notes, `impls/Misc.scala`). F-182's opening could cover a `dim` only by holding a second claim, so by the rule ("Where a claim goes", second item) the claims get a new entry, split from F-416 in this chunk, with R-26 and the test `DimWithoutDefaultWalk`; `proposals.md` says why it departs from the map. No FACTS entry owns dimensions (F-282 names `dim` static arguments in the export check only).
10. **F-181, claim 8: does R-50 cover the compiled path?** Partly, by reading. R-50's notes put the first stop in `ExprDisambiguator`, "a phase both paths run; the compiled path was not tried", and its class is "implementation gap (walk)". By grep, neither `ExprDisambiguator.scala` nor `CodeGen.java` has an `ArrayComprehension` case (only `FortressAst.scala` names it), so a compiled program stops at the disambiguator before the code generator. R-50's claim does not name the code generator's missing case. The claim stays in F-181 tonight as it stands; for F-34's chunk: cite R-50 for the shared stop, and add the code generator's missing case to R-50's notes rather than a new row (the shared stop hides it).
11. **The behavioural claims of F-362, F-372, F-378, F-387, F-389, F-400 and F-406.** Read against the tree:
    - F-362: `Symbol.rats` reads `"∑"` as `SUM` and `∏` in the same rule; `parser/Fortress.java` and `templateparser/TemplateParser.java` are tracked; `MicroGptFlat.fss` lines 23, 38 and 47 hold `∑`, `FlatArrays.fsi` lines 30 and 31 declare `^T`. Holds.
    - F-372: the report holds the choices (`rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3, at forks M1 and M2), but as the worker's, not "the batch's planner": "That case is the decision 'the lower type's declaration' below and the question for the curator" ("What the specification settles"). R-990, R-732 and R-571 are `FIXED`.
    - F-378: the tests exist; but see its consistency fail (R-1171).
    - F-387: `Operators.scala` writes a subscript math item as "a call of the subscript operator's method" (its comment beside `SSubscriptingMI`). Holds.
    - F-389: `NamingCzar.gensymArrowClassName(desc, sp, taken)` builds `desc$fn@<span>` and adds `#k` from 2 while `taken` refuses the name; `CodeGen.closureClassNames` is made once per compile. Holds.
    - F-400: `STypesUtil.overriddenNotProvided` and `providedAndOverridden`, `CodeGen.overrideBridges`, and the checker's message "has the modifier override and does not override any inherited declaration." (`OverloadingChecker.scala`) exist. Holds.
    - F-406: the three `CodeGen` members exist. Claim 7 holds, but not by F-406's evidence: see F-406.
12. **The giver F-352's claim 8 ("the search stays, and no compiled test reaches it").** Its best home is F-391, not the map's F-372. F-391 holds the second half already (its claim 6) and its report holds both: `rung-api-method-index/REPORT.md`, "The trait table's search by the prelude's names" (the instrumented run, no `@@TRAITTABLE-SEARCH` line) and "Decisions" 4, "The trait table's search stays (fork R1's default)". F-391's opening names the trait table; F-372's ("writes each inherited method once ...") would not lead a reader who searches for the trait table's search. The half that is new, that the search stays, is a worker's choice at a fork default and is marked so.
13. **For information (not this chunk's):** F-54's pointer to F-233 (map, section 8) was not read.

## The entries

### F-22: reword
Marks: P P P P F P.
- Ownership F: the entry restates R-320, which holds the message, the cause and the workaround: "so `fortress link` and walk print 'Could not find an implementation for API … on path' before any code is generated", "so files compiled one by one, without `fortress link`, die with `NoClassDefFoundError`", "Workaround: name the api after its component."
- Present meaning (plan): "The report names two repairs, neither built: ... for which three comments in `CodeGen.java` leave a place. Walk and `fortress link` need the first." A plan; cut, as the map says.
- Map against rule: the map cuts claim 4 as mechanism whole. By the rule the method to search for stays: `Linker.whoIsImplementingMyAPI` is the route of the entry's own claim (and R-320's cause, which the rule lets stay); only the message goes to the row.
- `LinkShell`'s `alink` and `clink` exist (`linker/LinkShell.java`). R-320 does not name them, so the sentence stays.

### F-23: reword
Marks: P P F P P P.
- Evidence F: the entry gives a report section only, and no kind; R-359 is `NEGATIVE-BOUNDED` with reproducer `none` (its probe is in the history). The entry should say that it was observed by the rung's probe and that which productions consume the comment was not traced (R-359's notes).
- The plan says "rewritten in place"; `createSpan` is the route and stays, though R-359 also names it.

### F-39: reword
Marks: P P F P P F.
- Evidence F: "In `tests/`, `compiler_tests/` and `other_compiler_tests/`, nine test files declare one." Twelve do (settlement 1).
- Consistency F: the opening says "a name substituted when the declaration is instantiated, on both paths"; F-267 holds that the compiled checker's abstract-method check does not substitute it. F-39 does not point to that limit, and a worker writing an `opr`-parameterised trait with an abstract operator method for the compiled path decides otherwise with the pointer (group O55).
- R-1157's sentence is near a bare verdict ("Walk dies on an object whose opr names its own operator method, which the compiled path runs"); R-1157 holds the rest.

### F-88: reorganize
Marks: P P P P P P (its own text).
- It takes F-400's claims 4, 6 and 7 (the checker refuses an `override` that overrides nothing; R-1107; R-1108), with `compiler_tests/XXXOverrideNothingCompiled` (claim 4's test, which moves) and F-400's report pointer, `compile-ladder/rung-override-compiled/REPORT.md`, "What changed and why" (copied). Claim 4's "as the traits chapter and walk do" needs a pointer for walk's refusal (F-147, chunk overloading).
- Opening: two claims joined by "and" ("reads what a trait or object provides ..., and checks an overriding declaration's return type"); with the override claims in, the opening should name what they share, the checker's reading of inheritance and override.

### F-226: reword
Marks: P P P P F P.
- Ownership F: two closed rows are cited for properties that the tests hold: "keeps its own `R` (R-561)", "the checker's messages print that form (R-627)". Both are `FIXED`; the rule cuts a closed row's number where it is not the evidence. The plan says the entry stays as it is; this is the only change.

### F-233: keep
Marks: P P P P P P. Opening one claim; no row, no line number; nothing comes or leaves. `Array3`'s `asString` holds the form (`Library/FortressLibrary.fss`, local `plane` calls `row`, no return type); the three tests exist.

### F-267: reword
Marks: F P U→P (by reading) P F P.
- Scope F: "The compiled checker refuses a subtrait that inherits an abstract method named by an operator static argument". The check runs on object declarations and object expressions; it refuses an object below the instance whose concrete method carries the actual operator's name (settlement 2; the probe's message "The inherited abstract method ODOT ... has no concrete implementation" is the object check's).
- Evidence: "Observed in the probes `OprSingle` and `OprInstancesOplus`; no ledger row or test holds it." The probes were never tracked; the refusal holds by reading at the base (settlement 2). The entry should say: read in the code at the base, observed on 2026-09-26 by probes not kept.
- Ownership F: a line number, "`AbstractMethodChecker.scala:100-101`"; the method `checkObjectDeclaration` takes its place.
- Defect with no row: write the row the judgement asked for (section 9, item 3): implementation gap (checker), `basic/trait-parameters.tex`, "Operator Parameters" (the specification's sentence at its "inherits methods whose names are the actual operator names"), reproducer `none`; the writer chooses the status (the probe ran and is gone; see the template). The entry keeps the bare verdict with that row.

### F-320: reword
Marks: P F P P P P.
- Present meaning F: "By F-34's measure on `dbf4825e0`'s code, taken once, all nine of the library's declarations that stopped at 'Can't compile LetFn' emit." Superseded by F-34's 0 (settlement 3); removable.
- The three refused forms are near bare verdicts with R-304, R-1203, R-1204 (the skill's `compiler.md` lists their messages). The varargs sentence names its own condition and F-390.

### F-325: reorganize
Marks: F P P F F P.
- Scope F (the opening): it holds limits and a second claim: "the other partial calls stay refused, and so does such a call where a declaration at or below the resolved one is generic or its own dispatch would hold a functional method." By the rule the opening states the main claim only.
- Comprehension F: one 2,705-character line, whose opening alone runs four clauses.
- Ownership F: the refused forms and messages restate R-818, R-1216 and R-1217 ("Refused with 'Can't compile a dispatched call whose arguments are not all type assumptions': a partial call of a functional method; ..."); they leave as bare verdicts (settlement 7).
- It takes F-391's claims 4 and 5 (a call at an assumption runs the trait's body, also over an object's override, `CodeGen.hasBodyInItsTrait`; R-1088), with `compiler_tests/AsIfApiTraitOverrideCompiled.test` (moves) and `AsIfApiTraitCompiled.test` (copied: it serves F-391's claim 3 too), and the pointer `rung-api-method-index/REPORT.md`, "What changed and why" (copied). R-1088's reproducer is the row's.
- Map against rule: the map's claim 8 treats "a binding takes a tuple under one apart into its plain elements" as a defect; it is a property with its test (settlement 7).

### F-338: reword
Marks: P P P P P P.
- The plan says rewritten in place; no check fails on the text.
- Map against rule: the map cuts claim 3 ("`STypesUtil.allMethods` already gives them that name (F-391), so this renaming changes no entry") as history. It is a present mechanism and the worker's choice to leave `firstSupertraitMethods` as it is (`rung-api-method-index/REPORT.md`, "Decisions" 5). Without it a reader misreads claim 2 and takes `firstSupertraitMethods` for the cause of the compile, so by the test it stays, in fewer words, or claims 2 and 3 become one sentence that names `STypesUtil`'s gathering as the cause (F-391).

### F-391: reorganize
Marks: P P P P F P.
- Ownership F: claims 4 and 5 are on F-325's subject (moved, see F-325). The opening holds a second claim: "and no compiled test reaches the trait table's search by the prelude's names."
- It takes F-352's claim 8 (settlement 12), beside its own claim 6, marked as a worker's choice (`rung-api-method-index/REPORT.md`, "Decisions" 4). The map's receiver was F-372; `proposals.md` says why.
- R-1089 names F-391 ("`CodeGen.hasBodyInItsTrait`, since `90ee716db`; F-391") and P-38 ("Until the switch-over (P-38)"): rewrite the row without both.

### F-392: reword
Marks: P P P P P P.
- No check fails. The plan says rewritten in place, so it cannot be kept; the change is small: "A bound that is another type variable is not read, since the checker refuses the call first (R-1093)" becomes a bare verdict, since R-1093's notes hold the code generator's half.

### F-393: reorganize
Marks: P F P P F P.
- Present meaning F: "Before, a later closure or task ... captured the arm's slot ...: 'VerifyError: Bad local variable type' (R-1078)." History; R-1078 is `FIXED`.
- Ownership F: a line number, "`compiler/codegen/CodeGen.java:4904-4910`"; and a one-run measurement on a scratch copy before the switch-over, on another subject: "in one run on a scratch copy with the switch-over rehearsal's patch ... `Hello` runs ... ASM's verifier refuses none of `FortressLibrary`'s 4,694 methods, and 2 methods in all, both in `RangeInternals` (R-1054), with 1,092 template classes skipped." F-396 holds the present ("a program compiled against them runs with the JVM's verifier on, as `Hello` does") and R-1054 the two methods.
- Map against rule: the map keeps claims 3 (evidence) and 4 (claim). By the test of "What stays", a reader decides the same from F-396 and R-1054; claim 4 can be removed or cut to a pointer to R-1054. Settlement 5 on the patch and R-1078.

### F-394: reword
Marks: P P P P F P.
- Ownership F: a count that each landing replaces: "so the count and the distance stay 0". The distance stage's entry owns it (F-34 names it "the distance stage's (F-53)"); point to it.
- The dotted-method departure restates R-1094's mechanism ("still reads the trait's receiver as the intersection"); a bare verdict with R-1094 serves. "Its other components still hold some (R-1095)" is already a bare verdict.

### F-409: reword
Marks: P F P P P P.
- Present meaning F: "The one library's 2208 classes held 25 methods twice on the base and hold none" — a repair's before and after; the property that stays is "holds none", by the measure of its day.
- Claim 6 names no row: settlement 6.

### F-362: reorganize
Marks: F P P P F P.
- Scope F (the opening): two subjects joined by "and": "The signs for sum and product are accumulators, and an api's operator header takes what a component's takes."
- Ownership F: line numbers ("`explorations/run-c4/src/MicroGptFlat.fss:23`, `:38` and `:47`", "`FlatArrays.fsi:30-31`", "the model's lines 23 and 47"); and a claim on another subject, the repository's generated parsers: "The build after a grammar edit regenerates the two tracked parsers, ... and the edit's commit holds them."
- Map against rule: the map keeps that claim in F-362. No entry owns it and no opening would lead a reader to it (F-100's opening is the caches'; the skill's `sources.md` speaks of `Fortress.ast`'s outputs only). It changes a decision (commit the regenerated parsers with a grammar edit), so it needs a new entry, or a line of the skill's building reference listed for the skill writer; `proposals.md` says which.

### F-363: reorganize
Marks: P F P P F P.
- Present meaning F: "The one node kind that the parser builds for a single item is the one the parenthesised spelling built, so neither the checker nor the code generator changed." Its second half is history (the map's note).
- Ownership F: line numbers ("`parser/Expression.rats:386-400`", "`interpreter/evaluator/Evaluator.java:957-962`", which is now near 955-962); R-1163's workaround restated: "so write `(a[1]^2)!`" (R-1163 holds it).
- Settlement 8: claim 9 gets R-1114.
- It takes F-387 whole (merged) and F-398's claims 1 and 2 with copies of claims 10 to 12 (F-398's walk tests and report pointer). Its opening should then name the math items after a primary, the subscript among them; today it names a superscript after a dotted access and a parenthesised call only.

### F-369: reorganize
Marks: P P P P F P.
- Ownership F: line numbers ("`Decls.scala:272-277`", "`Decls.scala:324-336`", "`CodeGen.java:7042-7049`", "`MicroGptFlat.fss:72`"); closed rows cited as defects: "(R-1029, fixed ...)", "(R-1031, fixed)".
- It takes F-398's tuple-binding claims (3 to 12; F-398 merges into it).
- Map against rule: "a binding of wildcards alone never evaluates its right side (R-1011)". R-1011's claim and notes speak of an assignment that a later initializer makes and do not name the wildcard case; the wildcard case is the worker's choice (`rung-tuple-binding/REPORT.md`, "Decisions" 3: "a binding of wildcards only emits nothing"). Mark it so, beside R-1011 for the first-read rule it follows from.

### F-372: reorganize
Marks: F F F P F P.
- Scope F: "the checker refuses that form where the traits are self-typed and generic (R-1037)". R-1037 says where the traits have static parameters ("accepts the same object where the traits have no static parameters"); its example is F-bounded, but the row does not limit it to self-typed traits.
- Present meaning F: a status phrase, "and the curator has not decided them"; the rule cuts words that wait for the curator.
- Evidence F: "The batch's planner chose both readings as defaults". The report gives them as the worker's decisions at the plan's forks M1 and M2 (settlement 11); mark "a worker's choice (`rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)". No `deliberate` row holds either.
- Ownership F: closed rows for properties: "(R-990, fixed)", "(R-732, fixed)", "(R-571, fixed)".
- Incoming: the map sends F-352's claim 8 here; settlement 12 sends it to F-391. If the writer follows settlement 12, F-372 takes nothing.

### F-378: reword
Marks: P F P P P F.
- Present meaning F: a plan word, "the one library's own arrays run compiled only after the switch-over".
- Consistency F: R-1171 holds that under the selection of the one library a pair subscript `w[i,j]` on an object below `Matrix` dies ('NoSuchMethodError'), the library's `Matrix` alike with the verifier off, and that with the verifier on the library's matrices stop first at R-1054. So "only after the switch-over" promises what the tree does not do; the limit is R-1171 and R-1054 now.
- R-1171 names F-378 ("at the pair's two elements (F-378)"): rewrite the row without it.

### F-387: reorganize (merged into F-363)
Marks: P P P P P P. All five claims move to F-363 by the map; its test `compiler_tests/SubscriptThenSuperscriptCompiled.test` and its report pointer go with them. Live citers: the skill's `references/sources.md` (the line on `tests-writing.md`, which says "walk still fails (F-387 ...)", a provenance line now stale since F-398) and `review-queue.md`, item 595; both go to `repoint.md`.

### F-389: keep
Marks: P P P P P P. Settlement 11 reads the naming in the code. The opening states one naming rule; `#2`, `#3` are the names a search uses. "So F-34's measure emits the one library's `LexicographicOrder`" is true today (F-34 refuses none) and the map keeps it as evidence. No row, no line number, nothing comes or leaves.

### F-398: reorganize (merged into F-369)
Marks: P P P P F P.
- Ownership F: two subjects (the map); line numbers ("`interpreter/evaluator/Evaluator.java:1054-1056`", "`interpreter/rewrite/DesugarerVisitor.java:854`, `:868-877`, `:878-893`, `:897`"), the methods `evalAndInvokeMethod`, `mathItemApplication` and `DesugarerVisitor` taking their place.
- Claims 1 and 2 go to F-363, claims 3 to 12 to F-369, with 10 to 12 copied to F-363. "this message is a worker's choice, not a decision of the curator" becomes the marked choice with its report section.

### F-399: reword
Marks: P P P P F P.
- Ownership F: line numbers: "`compiler/OverloadSet.java:2361-2367`, `:2499-2512`, `:1538`, `:1876`" (the map cuts claim 3). R-724 and R-594 are bare verdicts.

### F-400: reorganize
Marks: P P P P F P.
- Ownership F: two subjects (the code generator's override; the checker's refusal), and line numbers ("`STypesUtil.scala:1798-1812`", "`CodeGen.java:1224-1237`", "`:1476-1484`", "`OverloadingChecker.scala:424`, `:763-789`").
- Claims 4, 6 and 7 go to F-88 (see F-88). The two walls cite R-1106 and R-1230 now (`ee309cb94`), the map's claim 5.
- Live citers of F-400 for the checker's claim: `tools/orientation/regression/key.md`, lines 167, 172 and 173 cite F-400 for "the checker refuse an `override` that overrides nothing"; after the split they cite F-88 for it (`repoint.md`). The skill's `sources.md` lines that cite F-400 for the code generator's `override` keep it.

### F-406: reorganize
Marks: P F F P F P.
- Present meaning F: "The curator has decided neither." A status phrase; the choices stay marked as "a default of the plan" and "a worker's choice" with `rung-compiled-missing-methods/REPORT.md`, "8. Decisions" 4.
- Evidence F: claim 7, "A comprised object's functional method at a narrower return type than its trait's type checks, since the signatures read `self` at the trait (F-408)", is held by none of the entry's tests or report: `FunctionalMethodComprisedObject` and `ComprisesSelfAbstractFunctionalMethodCall` test the overload method; the narrower return was R-1127, refused by the checker in this rung's skeptic (`SKEPTIC.md`, `SkFmNarrow`) and fixed by `da5f70777`. Its test is `compiler_tests/ComprisesFunctionalMethodNarrowedReturn` and its report `rung-checker-most-specific/REPORT.md`, "What changed and why", item 1; F-408 already lists that test. Kept tonight for F-225 with that test and pointer.
- Ownership F: the opening joins two code-generator claims by "and"; claim 7 is on the checker's subject.
- For the receiver's chunk: F-225's opening is scoped to self-typed traits "with no `comprises` clause, or one that lists only `...`"; claim 7 is about a trait whose `comprises` clause lists types, which F-225 holds only in its body. F-408 (chunk export), which holds the test and the reading, may be the better home; the judge lists it.

### F-414: reorganize
Marks: P P P P F P.
- Ownership F: the opening joins two subjects that share only their rung: "loads an object whose `extends` clause names one trait twice, and runs a local `var` of a tuple type." Claim 3 is kept for F-117 (chunk runtime) as a sentence of its own, with both tests and the report pointer.

### F-416: reorganize
Marks: P P P P F P.
- Ownership F: four subjects in one opening: "accepts a `dim` without its `default` clause and an object expression's own members, refuses under walk an undeclared operator in a chain, and deletes a grammar run's parser folder at exit."
- Settlement 9: claims 1 and 2 need a new entry, not F-182; the writer splits it here, with `tests/DimWithoutDefaultWalk.fss` and the report pointer (copied).
- Claims 7 and 8 are kept for F-419 and F-100, each with its own test and the pointer. For their chunks: F-419's opening ("Walk refuses a cyclic type hierarchy at load") and F-100's (the caches folders) would not lead a reader to an undeclared chain operator or to the `fortress<random>rats` folder as they stand; the receivers' writers widen them or the claims need their own entries. F-403 points to F-416 for claim 7.

### F-368: reword
Marks: P P P P F P.
- Ownership F: a defect with no row: "the code generator compiles no array literal (the `fortress-repo` skill's `references/compiler.md`), so such a line does not compile." No row holds the code generator's missing case for an array literal (grep of the ledger for array literal with codegen or compiled); the specification asks for it (`basic/expressions/aggregate.tex`, "Array Expressions"). A new row (implementation gap (codegen)); the entry keeps the condition with that row. The skill's list stays as it is.
- The plan says the entry stays as it is; this new row is the only change.

### F-181: reorganize
Marks: P P P P F P.
- Ownership F: a row number and two claims in the opening ("... emitting nothing for the clause, and refuses every function or method with a contract (R-701)"); a closed row for a property, "(R-812, fixed; F-384)"; a sentence that restates R-701: "Walk checks a function's `requires` clause and raises `CallerViolation`."
- Claim 8 stays tonight for F-34 (settlement 10); claim 9, "A local function compiles as a closure, except in the forms that F-320 names", is cut by the map (no decision on `where` clauses turns on it; F-320 owns it).
- R-701 names F-181: rewrite the row without it.

## Rows to rewrite because they name an entry of the chunk

R-701 (names F-181), R-1089 (names F-391 and P-38), R-1171 (names F-378). No other row names an entry of the chunk.

## New rows that the settlements ask for

- F-267: the compiled checker's abstract-method check does not put the operator argument into an inherited abstract operator method's name (settlement 2).
- F-368: the code generator has no case for an array literal (F-368's line).
- F-409: two methods equal only at an instance are not caught (settlement 6), `CONTESTED`, or kept as a limit.
