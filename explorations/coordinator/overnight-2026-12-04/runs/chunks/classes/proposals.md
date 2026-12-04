<!-- The writer's proposals for the re-sort chunk "classes", 2026-12-04: for each of its 28 entries, where each claim of its old text stands now, by the claim numbers of plan.md, the departures from the map, each sentence added and the decision that it changes, the meaning, and the questions; each whole line is in clean.txt and in proposals.apply or splits/. -->

# Proposals for the chunk "classes"

Files: `proposals.apply` (24 entries, 2 merges: F-387 into F-363, F-398 into F-369), `splits/F-362/` and `splits/F-416/` (each a kept line and one new entry), `proposals.rewrite` (R-701, R-1089, R-1171), `proposals.add` (R-?1, R-?2, R-?3), `repoint.md`, `concepts.md`, `clean.txt` (28 lines). F-233 and F-389 stay as they are (assessment: keep). Nothing was run; every settlement is a bounded read, mostly the assessor's (`assessment.md`), which I followed.

Rows for the coordinator to close: none is `POSITIVE-VERIFIED`.

## The fix round, from `check.md` and `cold-read.md`

- F-22: restored, as coverage, "The link step rewrites such a reference to the component only when the repository names it" (the old text's), so that the repair's one place stays the repository; `LinkShell` named as `linker/LinkShell.java`; "refuse the program at link or at load", since walk generates no code.
- F-39: the compiled path writes the operator's name into the mangled names of the class and its methods, once, at instantiation; "On neither path does code read the operator at run time" (`perf-probes/nat/opr-kind-history.md` section 3 says it of both paths).
- F-88: "equal parameter types included" replaced by its source's reading: an `override` at an inherited declaration's own parameter types overrides nothing; R-1107's sentence said plainly.
- F-267: "read in the code at the base" replaced: "read in the code (R-?1 gives the commit)".
- F-320 (the cold read, mild): the opening has its verb; "guards" said as "the walk tests of the same programs".
- F-325: the dropped condition restored: "of an overloaded method whose receiver is assumed too"; "among them" marks the list as open (`compiler.md` refuses one more form).
- F-338: the test's folder named.
- F-391: the search said in full, from its report section; "the special arrow" said as the arrow that `OverloadingOracle.lteq` compares.
- F-393: R-983's pointer now says what stays open: a task still captures `r` and never reads it.
- F-394: "the checker count" restored beside the distance; P-146 given its words.
- F-362's new entry (rule): the opening holds one claim; the commit of the parsers is marked as a worker's choice ("Decisions" 5), with its reason, which the skill's `toolchain.md` does not give: the build decides by file dates, so a checkout runs the committed parser. I kept it rather than remove it, since that reason changes what a worker does after a grammar edit on a branch that is gathered later.
- F-363: coverage restored, "of these, only a subscript is compiled by a test, `Maker.f()[5]^2`"; "may write" restored from F-387, with the forms named (`x[5]^2`, `g[1][2]`, `x[5]k`); "a call in parentheses, as `(f(x))`" in the opening.
- F-369: the rebuilt tuple's type and the second check said plainly, the second from `Decls.scala`'s comment and code.
- F-372: "Both readings" named; the two-path case says that the code generator writes the lower declaration by the first reading.
- F-378 (the cold read): the class loader's sentence reworded, same meaning.
- F-406: the setter's call said as the dotted call `c.t(v)`, with no arrow; "the batch plan's default (fork M2)".
- F-416: claim 8's place, for the judge: the chunk harness makes a new entry for it, not F-100 (`harness/proposals.md`).
- Rows: R-1089 keeps P-38's substance in words ("The prelude's text is not repaired, by the curator's decision"); R-?2's claim now says that the class writer does not see the case, as `SKEPTIC.md` says.
- `concepts.md`: six concepts added; the two false skill lines added; the false "Missing, not false" line removed (`toolchain.md:15` names the parsers). `repoint.md`: `key.md:165` corrected to `:166`.
- Meaning lines below stay true: every fix is wording, or a restored claim of the old text.

## F-22

- Claims: 1, 2, 3, 6 stay. 4: `Linker.whoIsImplementingMyAPI` stays as the route; its message goes to R-320, which holds it (a departure from the map's "cut", as the assessment and the rule on routes ask). 5: a bare verdict with R-320; the message `NoClassDefFoundError` is the row's. 7: removed, a plan. Decision looked for: a worker who repairs the linking reads the report and R-320 for the ways; the entry's "the missing step is the repository's" already says where. 8: the workaround is R-320's ("Workaround: name the api after its component"). 9: stays.
- Meaning: unchanged.

## F-23

- Claims 1 to 3 stay. Added: "Evidence: observed by the rung's probe; which productions take in the comment was not traced", from R-359's notes and status. It tells a worker that the span's cause is bounded, not traced.
- Meaning: unchanged.

## F-39

- Claims 1, 2, 7, 8 stay. "no code reads it at run time" moved from the opening to the body, so the opening holds one claim. 3 stays. 4: "nine test files" was false (twelve by a strict grep at the base, settlement 1) and is a count that each landing of a test changes. Kept as "only test files declare one", which is what condition 3 needs. 9: a bare verdict with R-1157; its test is the row's reproducer. 10 stays.
- Added: "The compiled checker's abstract-method check does not substitute it (F-267)." Decision: a worker who writes an `opr`-parameterised trait with an abstract operator method for the compiled path decides otherwise with this limit (assessment, group O55).
- Meaning: unchanged, but for the false count.

## F-88

- Own claims 1 to 5 stay. Comes in from F-400: claim 4 (the checker refuses an `override` that overrides nothing, with its message and `providedAndOverridden`), claim 6 (R-1107) and claim 7 (R-1108), with the test `XXXOverrideNothingCompiled` (moved) and the report `rung-override-compiled/REPORT.md`, "What changed and why" (copied). "As walk does" now points to F-147, walk's refusal.
- Opening: "reads what a trait or object provides, and what an `override` overrides, by the traits chapter's inheritance". A reader who searches for the checker's refusal of `override` finds it there.
- Meaning: unchanged.

## F-226

- All claims stay. The closed rows' numbers R-561 and R-627 cut; the tests named hold the properties.
- Meaning: unchanged.

## F-267

- Claim 1: corrected. The check runs on object declarations and object expressions only (`check()` takes an `ObjectTraitIndex`), so it refuses an object below the trait, not a subtrait (settlement 2). Its message goes to the new row R-?1; the entry keeps the verdict with R-?1. 2 stays, with F-39. 3 stays, the line number replaced by `AbstractMethodChecker.checkObjectDeclaration` and `STypesUtil.gatherMethods`. 4: the probes' names and date go to R-?1; the entry says "read in the code at the base; observed once by two probes that were not kept". 5 stays.
- New row R-?1 (section 2), from the judgement's section 9, item 3. Status `NEGATIVE-BOUNDED`: the refusal was observed and its mechanism read, but nothing in the tree reproduces it now.
- Meaning: changed from "subtrait" to "object below the trait", from the code (settlement 2).
- Question for the curator: none.

## F-320

- Claims 1, 2, 4, 6, 7 stay. 3: each refused form names its own row (R-304, R-1203, R-1204, the ledger's split). 5: removed. Decision looked for: whether the library's local functions emit; a reader decides by F-34, which holds 0 refused today. No live file cites it.
- Meaning: unchanged.

## F-325

- Opening: the main claim only; its limits (the other partial calls, the generic forms) moved to the body.
- Claims 1 to 5, 9, 10, 12 stay. 6 and 7: bare verdicts with R-818, R-1216 and R-1217, each naming the forms that it holds; the messages and the `XXX` tests are the rows'. 8: R-919 and R-922 stay as verdicts; "a binding takes a tuple under one apart into its plain elements" is a property with its test (`AsIfTupleWalk.fss` asserts it as the specification's reading), not a defect (settlement 7; a departure from the map's grouping). 11 stays, with two tests added.
- Comes in from F-391: claims 4 and 5 ("A call at an assumption of a trait runs the trait's body, also where an object below overrides it (`CodeGen.hasBodyInItsTrait`), except ... (R-1088)"), with `AsIfApiTraitOverrideCompiled.test` (moved), `AsIfApiTraitCompiled.test` and `rung-api-method-index/REPORT.md`, "What changed and why" (copied). The opening, "compiles a type assumption ... at a method call's receiver, at a call's dispatched arguments", leads a reader there.
- Meaning: unchanged.

## F-338

- Claims 1, 2, 4, 5 stay. 3: kept, against the map's "cut". Decision: without it a reader takes `firstSupertraitMethods` for the cause of the compile and edits it; the method was left in place by a worker's choice (`rung-api-method-index/REPORT.md`, "Decisions" 5), now marked.
- Meaning: unchanged.

## F-391

- Claims 1, 2, 3, 6, 7, 8 stay. 4 and 5 moved to F-325 (above), with the test `AsIfApiTraitOverrideCompiled.test`. Claim 3 keeps a pointer, "what such a call runs, and where it stops, is F-325's", since its "a call at an assumption ... compile(s)" would otherwise be read without R-1088's limit.
- Comes in from F-352 (chunk runtime): claim 8, "the search stays". The half "no compiled test reaches it" was already claim 6 here. The map's receiver was F-372, whose opening ("writes each inherited method once") would not lead a reader who searches for the trait table's search; F-391's opening names the trait table (settlement 12). Marked as a worker's choice at a fork default (`rung-api-method-index/REPORT.md`, "Decisions" 4). The words "until the prelude goes" are that decision's ("it goes with the prelude"), and keep a worker from repairing it.
- The opening's second claim (no test reaches the search) moved to the body.
- R-1089 rewritten without "F-391" and "(P-38)" (proposals.rewrite).
- Meaning: unchanged.

## F-392

- All claims stay; claim 3 made a bare verdict, since R-1093's notes hold the code generator's half (`CodeGen.typeVariableMethodOwner`).
- Meaning: unchanged.

## F-393

- Claim 1 stays. 2: removed as history (the `VerifyError` before the repair; R-1078 is `FIXED`). Its condition, "even as its own binding or as a numeral's coercion parameter `r` (R-983)", is kept as a present property, since it is the case the test holds. 3 and 4: removed, against the map's "stays". Decision looked for: whether a program compiled against the one library runs with the verifier on, and which library methods fail it; a reader decides by F-396 (a program runs with the verifier on) and R-1054 (the two `RangeInternals` methods). They were one run on a scratch copy with a patch, on another subject than the entry's. No live file cites them. 5: cut with them; R-1054's notes hold `RangeInternals`. 6: removed (a line number). 7, 8 stay; the report section "The repair in the scratch copy" goes with claims 3 and 4.
- Meaning: unchanged for what stays.

## F-394

- Opening: the limit "but not in an object expression (R-1097)" moved to the body.
- Claims 1, 2, 4, 5, 7, 8, 9 stay. 3: R-1094's mechanism ("still reads the trait's receiver as the intersection") left to the row. 6: "so the count and the distance stay 0", a value that each landing replaces, becomes "so they add nothing to the distance (F-53)", the entry that owns it.
- Meaning: unchanged.

## F-409

- Opening: one claim; the three methods and the written-once bridge moved to the body.
- Claims 1 to 4, 7, 8 stay. 5: the before (25 methods twice) goes to the history; the after stays as the rung's measurement. 6: filed as the new row R-?2, `CONTESTED` with reproducer `none`, since the specification asks for the case (settlement 6) and no program shows it. The entry keeps "not caught" as a bare verdict.
- Meaning: unchanged.

## F-362 (split)

- Kept line (`splits/F-362/kept.md`): claims 1 to 5, 7, 9 to 11. Claim 8's line numbers cut; the files stay. Claim 9's "the model's lines 23 and 47" becomes "two of the model's sums".
- Opening: "Two operator forms parse on both paths: the signs `∑` and `∏` ... and a postfix exponent operator declared in an api." One claim that names both forms; the old opening joined two claims by "and".
- New entry (`splits/F-362/new-1.md`, section "The harness and the gate"): claim 6, the build regenerates the two tracked parsers after a grammar edit, and the edit's commit holds them. A departure from the map, which kept it in F-362: no entry owns it, and no opening would lead a reader to it (F-100's is the caches'). Decision: a worker who edits a `.rats` grammar commits the two regenerated files. Its evidence, the report's "Points to report reached", item 7, is added from the source. It is also listed for the skill writer (`concepts.md`).
- Meaning: unchanged.

## F-363 (takes F-387 and part of F-398)

- Opening: "On both paths, the math items that follow a primary apply in turn to the whole primary before them: a superscript after a dotted access or a parenthesised call, and a superscript or subscript after a subscript." It names what F-363, F-387 and F-398's claim 1 share; the old one named only the superscript after a dotted access and a call.
- Own claims: 1, 2, 3, 5, 8, 11, 12, 13 stay. 4: the line number cut, the file kept. 6: its first half stays as mechanism ("for a single item it builds the node kind that the parenthesised spelling built"); "so neither the checker nor the code generator changed" removed as history. 7: the line number cut, `Evaluator`'s postfix branch named. 9: a bare verdict with R-1114 (settlement 8: the specification asks for the form). 10: now stated in the entry, since F-387 and F-398's claim 1 come in. 14: stays as a verdict with R-1163; the workaround `(a[1]^2)!` is the row's.
- From F-387: claims 1 to 5. From F-398: claims 1 and 2 (walk's subscript with all its indices, `evalAndInvokeMethod`), with copies of claims 10 ("a program for both paths writes these forms unparenthesised"), 11 (only `tests/SubscriptThenSuperscriptWalk.fss`, the one walk test of the subscript; the other three test the tuple binding) and 12 (the report pointer).
- Meaning: unchanged.

## F-387 (merged into F-363)

- Each claim: above, under F-363. Live citers: `sources.md:1435` and `review-queue.md:991`, item 595 (`repoint.md`).

## F-369 (takes F-398's claims 3 to 12)

- Opening: "A top-level tuple binding runs its right side once on both paths, and each name is a variable of its element's type." The walk half is new to it with the merge.
- Own claims: 1, 3, 4, 5, 7, 12, 13 stay. 2, 3, 4: line numbers cut. 6: "a binding of wildcards alone never evaluates its right side (R-1011)" is marked as the worker's choice (`rung-tuple-binding/REPORT.md`, "Decisions" 3), since R-1011 does not hold the wildcard case; R-1011 stays beside the first-read rule that it is a defect of. 8: cut, as the map says (F-58 holds the model's checker sites). 9: now stated in the entry, with the merge. 10 and 11: the closed rows' numbers cut for their tests (`LocalTupleBindingMixedTypes`, `XXXLocalTupleBindingMixedRefused`; `TupleBindingIfBranchesCompiled`, R-1031's reproducer, added to the tests).
- From F-398: claims 3 to 9 as sentences; claim 4's line numbers replaced by `DesugarerVisitor.forVarDecl`; claim 8 ("this message is a worker's choice, not a decision of the curator") becomes the marked choice, "a worker's choice (`rung-walk-subscript-tuple-binding/REPORT.md`, "Decisions")"; claim 9 a bare verdict with R-1105; claims 10 to 12 kept (three of the four walk tests; `SubscriptThenSuperscriptWalk` went to F-363).
- Meaning: unchanged.
- Question for the curator: none. A note for the checker: the report's decisions do not number the message as a decision of its own; decision 3 builds the reference to the temporary that the message names. I cite the section, not a number.

## F-398 (merged into F-369)

- Each claim: above, under F-363 (1, 2, copies of 10 to 12) and F-369 (3 to 12). No live file cites it.

## F-372

- Opening: one sentence for the three parts of one claim (written once, from the lowest type, with a forwarder to an api trait's body).
- Claims 1, 2, 4, 8, 9, 10 stay. 3 and 7: the closed rows' numbers (R-990, R-571) cut; the properties stay, and the tests named are their reproducers. 4: R-732's number cut likewise. 5: "The batch's planner chose both readings as defaults, and the curator has not decided them" becomes "Both readings are a worker's choice (`rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)": the report gives them as the worker's decisions at forks M1 and M2 (settlement 11); the status words are cut. 6: "where the traits are self-typed and generic" corrected to "where the traits have static parameters", as R-1037 states.
- Incoming: none (F-352's claim 8 went to F-391; see there).
- Meaning: changed in claim 5 (whose choice) and claim 6 (the scope), each from its source.

## F-378

- Opening: one claim; the old one joined two by "and".
- Claims 1 to 5, 7 to 11 stay. 6: "the one library's own arrays run compiled only after the switch-over" was a plan word and promises what the tree does not do. It now says what holds: the shape compiles and runs against the prelude; against the one library, a pair subscript on an object below `Matrix` dies (R-1171), and with the verifier on the library's matrices stop first at R-1054 (consistency check, assessment).
- R-1171 rewritten without "F-378" (proposals.rewrite).
- Meaning: changed in claim 6, from R-1171 and R-1054.

## F-399

- Claim 3 (line numbers) cut, as the map says; the file stays named. All others stay.
- Meaning: unchanged.

## F-400

- Opening: the code generator's claim only; the checker's moved to F-88.
- Claims 1, 2, 5, 8, 9, 11 stay. 3: the line numbers cut, the methods named with their classes. 5: each wall names its own row (R-1230 for a method with static parameters of its own, R-1106 for a generic type's static parameter). 4, 6, 7: moved to F-88, with `XXXOverrideNothingCompiled`; the report pointer copied. Claim 9 now says "a valid `override`" and points to F-88 for the checker's refusals, since "may write `override`" alone reads as if the checker accepted every one.
- Live citers for the moved claims: `key.md` and `sources.md:1567` (`repoint.md`); F-292 (`repoint.md`, for the applier).
- Meaning: unchanged.

## F-406

- Opening: "The code generator compiles two calls on a class's members: a setter's call, ..., and a call that the checker leaves several declarations, ...". One claim; the old one joined two by "and".
- Claims 1, 2, 3, 5, 6, 8, 9 stay. 4: "The curator has decided neither" cut, a status phrase; the default and the choice are marked with the report's "8. Decisions" 3 and 4.
- Claim 7 stays in F-406 until the chunk comprises lands, then F-225, as its own sentence: "The checker accepts a comprised object's functional method at a narrower return type than its trait's, since the signatures read `self` at the trait (F-408; `compiler_tests/ComprisesFunctionalMethodNarrowedReturn`; `compile-ladder/rung-checker-most-specific/REPORT.md`, "What changed and why", item 1)." Its evidence is corrected: none of F-406's tests or its report hold it (assessment, F-406). The assessment notes that F-225's opening is scoped to traits without a listing `comprises` clause, so F-408 (chunk export) may be the better home: the judge names it.
- Meaning: unchanged, but for the evidence of claim 7.

## F-414

- Claims 1, 2, 4, 5 stay. Claim 3 stays in F-414 until the chunk runtime lands, then F-117, as its own sentence: "The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads it back." Its test `TupleLocalVarCompiled` and the report pointer are copied there.
- Opening: claim 1 only.
- Meaning: unchanged.

## F-416 (split)

- Kept line (`splits/F-416/kept.md`): claims 3 to 6, 9 and 10, and claims 7 and 8 for their receivers. Opening: "The front end checks each member in the scope that declares it: an object expression's members as the object's, and a local function after a nested block as a local function."
- Claim 7 stays in F-416 until the chunk overloading lands, then F-419, as its own sentence: "Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: 'Operator APPROX is not defined.'" with `tests/UndeclaredChainOperatorWalk.fss` and the report pointer.
- Claim 8 stays in F-416 until the chunk harness lands, then the new entry that the chunk harness makes for it, as its own sentence: "`RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one." with `RatsTempDirJUTest.java` and the report pointer.
- The assessment notes that neither F-419's nor F-100's opening would lead a reader to these claims as they stand; their writers widen the openings, or the claims need entries of their own.
- New entry (`splits/F-416/new-1.md`, same section): claims 1 and 2, the `dim` without its `default` clause and R-26, with `tests/DimWithoutDefaultWalk.fss` and the report pointer (copied). A departure from the map, which sends them to F-182 (chunk harness): F-182's declarations are those that both paths refuse in the index builder, but walk loads `dim Length` and only the compiled checker refuses a `dim` (settlement 9). F-182's opening could cover a `dim` only by holding a second claim. The chunk harness must therefore not add these claims to F-182; the judge lists this.
- Meaning: unchanged.

## F-368

- All claims stay. Claim 5: "the code generator compiles no array literal (the skill's `references/compiler.md`)" becomes "such a line does not compile, since the code generator has no case for an array literal (R-?3)". No row held it; the specification asks for the case. The new row R-?3 is `CONTESTED`: by reading, `CodeGen` has no `forArrayElements` case, and no program in the tree shows the message.
- Meaning: unchanged.

## F-181

- Opening: claim 1 only; claim 2 (the contract's refusal, R-701) is the body's first claim.
- Claims 1 to 5, 7, 10, 11, 13 to 15 stay. 6: removed. Decision looked for: how walk treats a broken `requires`; R-701's claim states it ("walk runs the contract, and a broken `requires` raises `CallerViolation`"). Key.md and PLAN cite F-181 for the `where` clauses, not for this. 9: removed, as the map says; F-320 owns local functions. 12: R-812's number cut (fixed); the property stays, with F-384 named for the kind environment. 13: the message is R-867's.
- Claim 8 stays in F-181 until the chunk runtime lands, then F-34, as its own sentence: "An array comprehension has no case either." For F-34's writer: cite R-50 for the shared stop in the disambiguator, and add the code generator's missing case to R-50's notes (settlement 10).
- R-701 rewritten without "F-181" (proposals.rewrite).
- Meaning: unchanged.

## Rows

- R-701: "F-181." cut. Nothing else changed.
- R-1089: "; F-391" cut; "Until the switch-over (P-38)." becomes "The prelude's text is not repaired, by the curator's decision; the placeholder goes with the prelude at the switch-over."
- R-1171: "(F-378)" becomes "as a compiled method takes a parameter of a declared tuple type".
- R-?1, R-?2, R-?3: new, as above. Each row is at most 1,107 characters (`wc -L`).
