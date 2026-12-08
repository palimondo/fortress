<!-- The record-landing checker's verdict on climb batch 38c's first round: each change of owed.md and each line of the writers' "Not in owed.md", pass or each failure with its class, its passage, its source and its correction, then the failures of mech-1.md. -->

# The check of round 1, climb batch 38c

Read: `owed.md`, `record.apply` (each line set against the entry that `facts-extract.sh` prints at 269de2a65, since `record.py apply` refused the file and the worktree holds no entry change), `rows.rewrite` with the ledger's diff, `cut-only.txt`, `entries-report.md`, `routing-report.md`, `mech-1.md`, `rows.md`, `plan.md`, `cites.md`, and `git diff 269de2a65 -- explorations/ ':!explorations/coordinator/PLAN-history.md'` (with PLAN-history's added heading lines, for the moves' reasons). The rules: `record.md`, "What an entry is" and "The pass"; `record-clarity/check.md`, step 1; `climb-batch-workflow.md`, "After the landing", step 2.

17 failures in 13 blocks: coverage 4, fidelity 6, form 4, subject 1, direction 1, routing 1 (the count by class is at the end).

## FACTS

### C1, F-53: pass
The entry holds one subject, the distance and the checker count at the last landed gate, with what each counts and how a move reads. It names no skill and holds no rule of work, and its form is that of a count's entry. Its figures are unchanged.

### C2, F-235: pass
Only line spans are cut: the three `TypeAnalyzer.scala` spans of owed, and the two `TraitTable.scala` spans under "Not in owed.md". Each file is still named, and the history keeps the spans (question 5). No sentence is added. "A new memo of the checker follows the same rule." is a rule of work. The direction class fails an entry that holds one, but `record.md`'s own rule keeps such a rule until a skill states it, and lists it for the skill writer, which the report does. No skill states it: `compiler.md:288`, step 5, states only the audit of a reused answer. C150 holds its move.

### C3, F-240: pass
One subject, the two stages' times at the last landed gate. No skill is named and nothing is changed; the figures are unchanged.

### C4, F-253 split into F-447: fail, coverage
- `record.apply` holds both new lines, and `F-253+` lists no entry that points to F-253. The moved account of the trait's method agrees with rung E's REPORT.md section 10: `GenericMethodBoundTraitWalk.fss` gives 'Cannot unify ZZ32 ... with Shape', unchanged, without the bound's words. The rewritten sentence, "Where the inference with conversion finds no instance, walk falls back to unification, where an argument outside a bound is a type error (F-447, an argument outside a generic's written bound).", is kept by question 1.
- **Failure (coverage, the split).** A pointer still means the moved claim at F-253. `cites.md:272` shows `.claude/skills/fortress-repo/references/sources.md:724`: "the unification that does not read the bound, F-253 (flags 14 to 17)". That claim is now in F-447. A skill line changes only by the skill writer's method, so the writer cannot repoint it.
- **Correction:** under "For the skill writer", name `sources.md:724` and the repoint it owes, F-253 to F-447 for "the unification that does not read the bound".

### C5, F-255: pass
The widened opening covers the body's readers of a type's parents and each provider's overloading check. A search for a conditional parent's ancestors now leads here (question 3). One subject; no skill named.

### C6, F-265: pass
The gather's restatement of F-447's refusal and its message is now the consequence for the library, with a pointer that carries its words. The new sentence, "So no library call meets walk's refusal of a tuple, `()` or an arrow at an `Object` bound (F-447, an argument outside a generic's written bound).", is kept by question 2: a worker who meets the refusal knows that no library declaration causes it.

### C7, F-268: pass
The opening is widened to array types, which the body states (`AbbreviatedArrayExtendsOneLibrary`; R-1087 under the prelude). Its limit stays in the body.

### C8, F-342 split into F-?1: fail, coverage; fail, direction
- **Done.** `record.apply` holds F-342's line and F-?1's. Of `F-342+`'s eight pointers only F-443 meant the array literal, and C34 repoints it. No skill line or PLAN line cites F-342 for the array literal (`cites.md:294-303`; a grep for R-1295, R-1151, R-1330 and R-1245 beside F-342).
- **The added sentences and the questions that keep them.** In F-342, "The checker's typing of a numerals' array literal is F-?1's." is kept by question 1. In F-?1, the opening is kept by question 2. "It does so only where every element is a numeral and no static argument is written." is kept by question 3. The R-1295, R-1330, R-1151 and R-1245 sentences are kept by question 2. Source, Evidence, Tests and Detail are kept by question 4.
- **Fidelity.** F-?1's R-1151 sentence holds: P-173 itself says that `g: RR64[3] = [0 1 3]` holds 0.0, 1.0 and 3.0, and that the checker refuses it (his words of 07:2x and 07:3x). The section, "The checker and the one library", is FACTS's.
- **Failure (coverage), mech-1's one failure.** The passage is `record.apply:63`, `## The checker and the one library`, written before F-?1 at :65 and before the POSITIONS entries at :68-81. By `record.py`'s header, a heading in an apply file governs the entries below it. So P-48, P-91, P-166, P-173 and P-182 stand under a heading that POSITIONS lacks: "line 68: POSITIONS.md has no heading 'The checker and the one library'". The provenance lines at :69 to :81 then follow refused lines. The apply is all or none, so no entry of C2 to C35 is applied in the worktree. `record.py check` and `lengths.py` (+0) therefore checked nothing of this round.
- **Correction:** move the heading and F-?1's two lines to the end of `record.apply`, after P-182's provenance line. That round's mech run is then the first real apply, and the first in which F-?1's placeholder resolves in F-342 and F-443.
- **Failure (direction).** F-?1 restates a row's cause in "One with a negated numeral, as `[-1 2 3]`, compiles, since the fold makes `-1` one numeral; only `fortress typecheck`, which skips the fold, refuses it (R-1330)." That `fortress typecheck` skips the fold is R-1330's claim and cause (`rows.md`, row 1330: "check a program without the numeral fold, so they refuse what `fortress compile` accepts").
- **Correction:** "One with a negated numeral, as `[-1 2 3]`, compiles; only `fortress typecheck` refuses it (R-1330)."

### C9, F-363: pass
The example leaves the opening, and the body keeps `(f(x))^T`. No sentence is added.

### C10, F-369: fail, subject
- **Fidelity: pass.** The writer departs from owed.md and does not cite R-1323, on a ground that holds. The numerals audit's tree is `0c906b96d7` ("seeded from ... `bec5d583c4`, the same code"). It does not contain `db390ed9e8`, and `git diff --stat bec5d583c4 0c906b96d7 -- ProjectFortress/src` is empty. Rung E's skeptic (`SKEPTIC.md`, section 4) gives `3.0` for `(RR64[2], ZZ32) = ([1 2], 3)` on the rung's build. `tests/TypedTupleArrayLiteralWalk.fss` holds the `ZZ32[2]` variable and the tuple binding over an `if`. The new sentence states what each source shows, with its kind ("observed in the skeptic's runs only"). R-1323 is open and contradicts the sentence, so a probe at the landed tree is owed (the report's "Decisions not taken"). That probe is the coordinator's, as C160 is for R-1130.
- **Failure (subject).** The passage is "Under walk an array literal inside a tuple bound at a tuple type is built at its element's array type (`interpreter/evaluator/values/Coercions.java`, `coerceTuple`): at `ZZ32[2]`, for a variable of tuple type and for a tuple binding over an `if` ...; at `RR64[2]`, ...". F-369's opening is "A top-level tuple binding runs its right side once on both paths, and each name is a variable of its element's type", and it does not cover this claim. `t: (ZZ32[2], ZZ32) = ([1 2], 3)` is one variable of tuple type, not a tuple binding. The skeptic's table shows the same build at a local, a `var` and its assignment, a parameter and a field, none of them a tuple binding. The claim answers how walk builds an array literal at a declared type, which is F-368's opening ("Under walk a top-level array literal with a declared type is built into the library array of that type"), and it changes with walk's coercion of the literal, not with the binding.
- **Correction:** move the sentence and its Detail clause to F-368. Widen F-368's opening to an array literal with a declared type, also as an element of a tuple whose declared type names an array type, and move "in the variable's cell" to F-368's body. F-369 keeps a pointer, "a typed tuple binding's array literal is built as F-368 gives (F-368, walk's typed array literal)".

### C11, F-381: pass
One subject, one opening sentence, the body in order, no skill named.

### C12, F-390: pass
- The writer departs from owed.md and aims the pointer at P-182, not F-444, on a ground that holds. Rung D's REPORT.md, "1. What changed and why", step 1: after the strike, `XXXOneLibraryRunVarargs.test` "passed ... and is promoted", before step 2 built the cover's call.
- "which names the api's `println(Any)` (P-182, the api's prints at `String` and `Any` only)" is kept by question 1.

### C13, F-408: pass
- Item 632 (part (a): "way (a), as landed ...; R-1286 and R-1292 hold the residue") grounds "a defect: the set's refusal is due in place of the call's error (R-1286)" and "a defect of the same kind (R-1292, ...)". Neither is shown as his decision.
- The words of the pointer to F-444, "a compiled call's dispatch across components", are kept by question 1. One subject.

### C14, F-433: pass
- The marker goes on the review's finding 2. The new sentence quotes `Specification/basic/overloading.tex:149-151` faithfully, and "so a declaration without static parameters has no parameter for them to fill" is the finding's own conclusion. The team's checker and walk already stand in the entry. "the specification read" adds its kind.
- The sentence is kept by question 4 and by question 2: a worker treats the rule as settled. The specification's lines are the revival's (`576b4c287cd`, the answer-9 revision). The entry says only what the chapter says, which holds.

### C15, F-443: fail, form
- The gather's cut is right, and the rehearsal's sentence is kept because P-33 cites F-443 for walls that stand one behind another.
- **Failure (form).** The round wrote F-443 (C34), and it keeps a status word: "no program shows it yet (R-995)". The writer names it under "Decisions not taken". "yet" waits on a future program, so it is status, which "What an entry is" bars.
- **Correction:** "no program shows it (R-995)".

### C16, F-444 split into F-282: fail, fidelity; fail, form (2)
- **Done.** Both lines are in `record.apply`. `F-444+`: F-390 now points to P-182, and F-408 to F-444 for the dispatch, not the cover. No skill line cites F-444. The opening widened under "Not in owed.md" is needed, since the cover is an exception to "the same name and header" (pass).
- **The added sentences and the questions that keep them.** In F-282: the cover sentence (question 2), "It builds P-182's cover." (the decision it builds), the limit (question 2), and the test and Detail (question 4). In F-444, the pointer "F-282, the export check's cover" (question 1).
- **Failure (fidelity, a condition lost).** The passage is F-282's "A declaration of a function covers another of its name where its parameter type is strictly wider and its return type lies below the covered one's ... (`ExportChecker.coveredBy`)". `ExportChecker.scala:625-628`, the writer's own ground ("as in the code (`ExportChecker.scala:617-639`)"), reads `oracle.lteq(f, g) && !oracle.lteq(g, f) && oracle.satisfiesReturnTypeRule(f, g) && returnBelow(ta, g, f)`. Its comment at `:620` reads "besides the Return Type Rule's f's below g's". So the cover also asks the covered declaration's return type below the covering one's. The sentence, read as the cover's whole condition, admits a wider `g: Any -> ZZ32` over `f: ZZ32 -> Number`, which the Return Type Rule's clause refuses.
- **Correction:** "covers another of its name where its parameter type is strictly wider, the pair meets the Return Type Rule (the covered declaration's return type below the covering one's), and its return type lies below the covered one's, as `Specification/basic/components/source-code.tex` asks of each satisfying declaration (`ExportChecker.coveredBy`)". In the limit, write "only the Return Type Rule's clause is read" for "the return clause is not read" (`returnBelow`'s comment: "the cover keeps the Return Type Rule's clause alone").
- **Failure (form, the body's order).** In F-282, "It builds P-182's cover." comes before "Limits: ...". "What an entry is" puts limits before the decision that an entry builds.
- **Correction:** move "It builds P-182's cover." after the Limits sentence, before "Gated by".
- **Failure (form, an account of how it came about).** F-444, written by this round, keeps "So a compiled call no longer runs only its chosen declaration's component, ...". "no longer" tells of the tree before the batch.
- **Correction:** "So a compiled call can run another component's declaration, and an api's covered declaration has no method of its own to call."

### C17, F-445: pass
Only the lines of the gate's list are cut. "the gate's step 7" adds no claim.

### C18, F-446 split into F-27 and F-274: fail, fidelity
- **Done.** The lines of F-446, F-27 and F-274 are in `record.apply`. `F-446+` lists no entry that points to F-446, and no skill cites it.
- **The added sentences and the questions that keep them.** F-27's `where` sentence is kept by question 2, and its evidence and Detail by question 4. F-274's sentence on R-1314 is kept by question 2, and its Detail by question 4. F-446's pointer sentence is kept by question 1. The skeptic's table holds both moved claims: the Meet Rule refusal, with "compiled: accepted (rc 0)", which R-871's claim covers, and the duplicate refusal (R-1314).
- **Failure (fidelity).** The passage is F-446's new "Walk's load check reads the clause too (F-27, a generic declaration beside a plain one; F-274, the No Duplicates Rule)." Its ground says the No Duplicates check does not honour the clause. F-274's new limit says such a pair "is refused as a duplicate too, though the clause puts its domain strictly inside the other's (R-1314)". R-1314 says the pair is refused, and that "By P-151 the clause bounds `T` ... and the pair is valid". The sentence lets a reader conclude that walk's No Duplicates Rule reads the clause.
- **Correction:** "Walk's load check reads the clause beside a plain declaration (F-27, a generic declaration beside a plain one), but its No Duplicates Rule refuses a declaration with the clause beside the same declaration without one (F-274, R-1314)." Place it before "Limits:", among the further claims.

### C19, F-447: pass
- The opening drops the message, which the trait's method does not print. The body gives each form its own message: the function's and the object's method by `joinPut`, and the trait's method by F-253's account (member environment with no parent, bound not read), which rung E's section 10 bears out. "as before" and "before the lattice's meet stops" are history and are cut (pass under "Not in owed.md").
- The rewritten sentences are kept by questions 2 and 3 (which message a worker meets, and why). The Tests and Detail additions are kept by question 4.

## POSITIONS

### C20, P-48: pass
- Before, the decision: "A type parameter that a call's arguments do not fix takes its bound, never `Bottom`." Where it applies: "The arguments leave a parameter unfixed when it occurs only in the result type; when two arguments meet at it with no narrowest type ...; or when dispatch, at run time, picks a generic declaration". What it requires: "Its instance is then the intersection of its upper bounds ... never the union of the arguments' types, and never the value's type alone."
- After: the same three, word for word.
- Only the why changes. Before: "the rule is the team's later word, from the POPL 2019 paper on multiple dispatch, and the curator trusts the team's later work above his own understanding". After: "the rule is the instance rule of the type group's POPL 2019 paper on multiple dispatch (F-271)". F-271's title states that instance rule. The rule that "Give as an entry's reason the ground of its own case" requires the change.

### C21, P-57; C22, P-71; C23, P-84: pass
Each holds one decision with its why, where it applies and what it requires. None names a skill or holds a rule of work.

### C24, P-91: pass
- Before, the decision: "What an object with no `asString` prints: its bare Fortress type name, walk's spelling, on both paths." After: the same. Where it applies and what it requires (no marker, no hash code; the debug marker in `asDebugString`) are the same.
- The change is the R-321 sentence. Before: "R-321: printing an object that declares or inherits a zero-argument member named `toString`, which overflows the stack. Once the compiled path reads the one library, every object inherits such a member, ... so every object with no `asString` meets the overflow." After: "R-321: printing, through the prelude's `Object`, an object that declares or inherits a zero-argument member named `toString`, which overflows the stack."
- The second sentence was false: R-321's claim says "through the prelude's `Object`", and "the one library's `Object`, whose `asString` is `self.ilkName`, does not overflow". F-123 agrees. The change is by the fewest words (the curator's rule of 2026-10-31).

### C25, P-98; C26, P-157; C27, P-160; C28, P-162: pass
Each holds one subject and names no skill. P-98's "The curator took it on the coordinator's recommendation." is the mark of a proposal that he assented to.

### C29, P-166: pass
Cut only (`words-subset.py`: 0 words added). The cut drops two wrong line citations, and the sentence names each declaration. The decision, where it applies and what it requires are unchanged.

### C30, P-173: pass
Cut only (`words-subset.py`: 0 words added). His array-literal sentence now follows "So `x = 3` is a `ZZ32` ...", whose "So" follows from the places that take the default. The decision, where it applies and what it requires are word for word the same.

### C31, P-180: pass
One decision, with its why, where it applies and what it requires. It names the `fortress-repo` skill: "the `fortress-repo` skill drops each passage that taught a worker to live with one". That breaks the letter of the direction rule, but the skill is the object of what he decided (his words of 2026-11-23, 08:30, "inflating skills with workaround instructions"), not a ground or a detail. Rewording it would change where his decision applies, which the POSITIONS rule of fidelity forbids. This is left as a conflict between two rules, for the coordinator.

### C32, P-182: pass
- Before, the decision: "the export check keeps the team's 2012 cover: a component's wider declaration satisfies an api's narrower ones", with the six declarations struck. Where it applies: the one library's api and the export check. What it requires: "the call names the api's wider declaration, whose header the component holds as its dispatch method ...; no forwarder method is built; and the specification's text states the note's rule."
- After: the same, word for word, with the mark "to which the curator answered "OK"" kept.
- Only the false sentence changes. "dies today (R-1098)" became "names the api's wider declaration (F-444)" (R-1098 closed by `aa0f065bd`, `CoverWiderCall`). "The way to repair it is" became "The way is", since nothing is left to repair. The change is by the fewest words.

## Other entries that the range made false

### C33, F-342's three markers: fail, fidelity
- The R-1151 marker is now in F-?1 and holds (C8). The R-980 marker holds: "a defect: P-173's conversion into the default refuses it, as at a typed place (R-980)". Item 502's settlement gives that ground in those words: "since P-173 converts it into the default by the same conversion as at a typed place".
- **Failure (fidelity).** The passage is "and so do the branches of an `if` or a `try` that end in numerals alone (...), where walk departs from P-173 and binds the taken numeral at its own default (R-1296)". Item 638 (review-queue.md:770) settles the `if` by P-173's text with `inference.tex:369-371`, but marks the `try` apart: "a `try` reads the same way (the coordinator's reading)". The sentence shows the coordinator's reading of the `try` as P-173, his decision. The sort's own suggested form was "walk's gap (R-1296)", and R-1296's class is "implementation gap (walk)".
- **Correction:** "where walk binds the taken numeral at its own default, walk's gap (R-1296)".

### C34, F-443's R-1151 marker: fail, fidelity
- **Failure (fidelity).** The passage is "The checker refuses: a numerals' array literal bound at a declared array type whose element type is not its numerals' default, as `RR64[3] = [0 1 3]`, which walk binds, against P-173 (R-1151; F-?1, the checker's array literal)". "against P-173" follows "which walk binds", so it reads as walk departing from P-173. P-173 says the literal holds 0.0, 1.0 and 3.0 "(the checker refuses both, R-1151)": walk's binding is what P-173 asks, and the checker departs from it.
- **Correction:** "..., which walk binds as P-173 asks (R-1151; F-?1, the checker's array literal)". The pointer words are right.

### C35, F-141: fail, fidelity; fail, form
- **Failure (fidelity).** The passage is "and the arguments' join where some argument is not below the bound but shares a subtype with it". Since rung E, no run shows that case. The report's "Decisions not taken" says so: "No run shows that case after the change". The kept join rests on `joinPut` refusing only a type that shares no subtype. The entry gives no kind for it, and its evidence (the base's tests, rung E's probe of the refusal) does not show it.
- **Correction:** state its kind, as "..., which `BoundingIntervals.joinPut` leaves to the join, read in the code; no run since rung E shows it", or cut the clause.
- **Failure (form, question 1).** The passage is "walk refuses the call, 'Unification error: Cannot unify Ob with A, the bound of T' (F-447, an argument outside a generic's written bound)". The refusal and its message are F-447's. This is the same restatement that C6 removed from F-265.
- **Correction:** "walk refuses the call (F-447, an argument outside a generic's written bound), observed in a probe". The added Detail is kept by question 4.

## The gap ledger

### C36, R-980: fail, fidelity
- The status (`NEGATIVE-VERIFIED`) and the class (`implementation gap (checker)`) follow item 502. The row names no entry. The class's one area is a choice that the report gives with its alternative.
- **Failure (fidelity).** Read whole, the row contradicts itself. Its claim says the numeral "is the `RR64` infinity on both paths, with no error". The new note says "The default refuses it, as a typed place does.", in the present tense, as if the tree refused it today. The ground (item 502: "refused, as at a typed place ... Fix for climb batch 39: R-980") says what is owed, not what the tree does.
- **Correction:** "The conversion into the default is to refuse it, as at a typed place; neither path does." The row's other sentences agree with F-342 and F-341.

### C37, R-1292: pass
"the repair reports the set's refusal in the call's error's place" is item 632's way (a). Read whole, the row agrees with F-408's sentence on R-1292 and names no entry.

## Checked and left as they stand

- **C38** (F-39), **C39** (F-368), **C40** (F-137), **C41** (F-65), **C42** (F-256), **C43** (P-151): pass. Kind "made false", weight none, no writer; each line's reason holds.
- **C44** (R-1130): pass. Its close is homed at C52 and C160.

## PLAN

- **C45, C46, C47** ("Runs.", "The live thread.", "Landed."): pass. They give 38c, `7a2a4bde8`, run 3, the 38c review and twenty-five batches.
- **C48** ("Next."): pass. Climb batch 39, phase 4's step 2, at his go, after the base build and the ladder's run again. No default is added.
- **C49, C50** (step 1 and the batch's line): pass. Both are moved. The landed line in PLAN-history has the form that `routing.md` prescribes. PLAN keeps no line of the batch in its phase (a grep for 38c finds only "Where we stand", step 2's ladder line and the new list lines).
- **C51** (PLAN.md:46): pass. Rewritten to its open part. It is mech-1's one `LOOK` line, and C51 gives its reason to stay.
- **C52, C53, C54, C55** (the four lines into climb batch 39): pass. Each comes from the review's Part 1 and Part 4 and has one home. R-1314 is only at :89, the generic cover's probe is only in the list for climb batch 39, and R-871 is at :89 and at the older review-routed line (:319).
- **C56** (R-770's line): pass. It adds the probe and the archaeology before any question goes to him (finding 3).
- **C57 to C64** ("Beside the steps"): pass. R-834 stands alone; R-1312 is at :91; R-1309 and R-1313 at :92; R-1306, R-1307, R-1308, R-1310 and R-1257 at :93, with the varargs run test and R-1098 gone; R-1311 at :94. Each row has one home.
- **C65, C66**: pass (weight none, no writer).
- **C67, C68, C69, C70** (the item lists at :77, :109, :120, :128): pass. The items left open match the queue's counts. Item 461's answer is on R-962, item 230's ("the explainers and ways on file") and item 31's ("fork 2, the bound, stays one") on the array design's line, as the triage gave them.

## PLAN lines moved to PLAN-history

- **C71, C72, C73** (climb batch 38c's two items and their heading): pass. Moved, with the review's finding 1 as the reason (PLAN-history: "which its review found to be no fork"). Their work is at C52 and C53.
- **C74** (PLAN.md:506, O.worker.1, item 636): pass. Moved, with the reason "which he reviewed on 2026-12-08 (review-queue item 636)". The item holds the time, 07:1x UTC.
- **C75** (PLAN.md:149, item 562, answered): pass. Moved word for word (plan-moves.py: 0 finished lines left). Its item is in part (a), "Settled at the triage of 2026-12-08", which PLAN-history's heading names as the reason, not his word.
- **C76** (PLAN.md:157, item 592, answered): pass, as C75.
- **C77** (PLAN.md:161, item 500, answered): pass, as C75.
- **C78** (PLAN.md:162, item 488, answered): pass, as C75.
- **C79** (PLAN.md:163, item 501, answered): pass, as C75.
- **C80** (PLAN.md:167, item 525, answered): pass, as C75.
- **C81** (PLAN.md:168, item 529, answered): pass, as C75.
- **C82** (PLAN.md:172, item 509, answered): pass, as C75.
- **C83** (PLAN.md:173, item 510, answered): pass, as C75.
- **C84** (PLAN.md:174, item 511, answered): pass, as C75.
- **C85** (PLAN.md:178, item 551, answered): pass, as C75.
- **C86** (PLAN.md:183, item 36, answered): pass, as C75.
- **C87** (PLAN.md:196, item 39, answered): pass, as C75.
- **C88** (PLAN.md:200, item 3, answered): pass, as C75.
- **C89** (PLAN.md:205, item 31, answered): pass, as C75.
- **C90** (PLAN.md:280, item 34, answered): pass, as C75.
- **C91** (PLAN.md:287, item 9, answered): pass, as C75.
- **C92** (PLAN.md:294, item 2, answered): pass, as C75.
- **C93** (PLAN.md:295, item 22, stale): pass, as C75.
- **C94** (PLAN.md:335, item 177, answered): pass, as C75.
- **C95** (PLAN.md:341, item 9, answered): pass, as C75.
- **C96** (PLAN.md:351, item 247, answered): pass, as C75.
- **C97** (PLAN.md:375, item 339, answered): pass, as C75.
- **C98** (PLAN.md:382, item 356, answered): pass, as C75.
- **C99** (PLAN.md:383, item 357, answered): pass, as C75.
- **C100** (PLAN.md:384, item 362, answered): pass, as C75.
- **C101** (PLAN.md:390, item 385, answered): pass, as C75.
- **C102** (PLAN.md:397, item 422, answered): pass, as C75.
- **C103** (PLAN.md:403, item 450, answered): pass, as C75.
- **C104** (PLAN.md:404, item 455, answered): pass, as C75.
- **C105** (PLAN.md:405, items 459 and 502, answered): pass, as C75.
- **C106** (PLAN.md:406, item 460, answered): pass, as C75.
- **C107** (PLAN.md:407, item 461, answered): pass, as C75.
- **C108** (PLAN.md:408, item 463, answered): pass, as C75.
- **C109** (PLAN.md:409, item 466, answered): pass, as C75.
- **C110** (PLAN.md:410, item 468, stale): pass, as C75.
- **C111** (PLAN.md:411, item 469, answered): pass, as C75.
- **C112** (PLAN.md:412, item 471, answered): pass, as C75.
- **C113** (PLAN.md:413, item 473, answered): pass, as C75.
- **C114** (PLAN.md:419, item 491, answered): pass, as C75.
- **C115** (PLAN.md:426, item 502, answered): pass, as C75.
- **C116** (PLAN.md:427, item 504, answered): pass, as C75.
- **C117** (PLAN.md:428, item 505, answered): pass, as C75.
- **C118** (PLAN.md:435, item 539, answered): pass, as C75.
- **C119** (PLAN.md:445, item 559, answered): pass, as C75.
- **C120** (PLAN.md:448, item 564, answered): pass, as C75.
- **C121** (PLAN.md:455, item 579, answered): pass, as C75.
- **C122** (PLAN.md:462, item 592, answered): pass, as C75.
- **C123** (PLAN.md:463, item 593, answered): pass, as C75.
- **C124** (PLAN.md:470, item 598, answered): pass, as C75.
- **C125** (PLAN.md:471, item 599, answered): pass, as C75.
- **C126** (PLAN.md:477, item 608, answered): pass, as C75.
- **C127** (PLAN.md:482, item 562, answered): pass, as C75.
- **C128** (PLAN.md:499, item 632, answered): pass, as C75. Its lead line at :380 is stale; see "The sort's omission" below.
- **C129** (PLAN.md:504, item 637): pass. Answered by his words of 07:2x UTC on that item, in P-173.
- **C130** (PLAN.md:505, item 638): pass, with a note. The move holds as stale by a decision. Item 638 is settled "by P-173's text, `Specification/basic/inference.tex:369-371`", and P-173's block of 07:33Z restores the condition "as inference.tex states it". The sort's ground, "his word of 07:3x", is his word on item 637, not on 638, and the item keeps the `try` as "the coordinator's reading". The PLAN-history heading claims no word of his.
- **C131 to C139** (the nine emptied headings, with their leads): pass. No heading is left empty under "Off the path, parked" (checked by awk).

## The review queue

### C140, the queue head's group: fail, routing
- The label and the count line are rewritten as owed gives them, and item 634's text is unchanged.
- **Failure (routing).** The group, now "**Climb batch 39**", holds item 634, whose own "Needed by" says it is not needed there: "Needed by: phase 5's first batch, for decision D; climb batch 39, the matrix and the library's `DOT` with boxed numbers, needs no answer" (review-queue.md:131). The head groups each item "by the work on PLAN's road that needs his word". The sort's line kept the item there ("item 634 stays under it").
- **Correction:** file 634's head line under "**Before microGPT compiles**" (PLAN, phase 5, the array design). Set the counts to Climb batch 39: 0 (or drop that group) and Before microGPT compiles: 8, and run `queue-check.py` again.

- **C141** (item 616): pass. R-1098 is repaired by rung D (`aa0f065bd`), and the mark of the proposal that he answered "OK" is kept.
- **C142, C143, C144**: pass (weight none, no writer). The routing writer filed no item and moved none to part (a), so no default became his word.

## Other notes

- **C145** (`suite-compiled.tsv:8-10`): pass. The new words agree with rung D's listing (`:162`), and "197 lines" stays the first form's count.
- **C146, C147** (`CLIMB-BATCH-38.md:662`, `:682`): pass. The marker goes as it does in F-433.

## For the coordinator

- **C148 to C164**: pass. Each has no writer, and its line gives its home outside this round. The entries writer adds one false skill passage beyond C148 and C149, `interpreter.md:40` on R-980, for the skill writer. C4 above adds `sources.md:724`.

## The entries writer's "Not in owed.md"

- F-282's opening widened to the cover: pass (C16).
- F-235's two `TraitTable.scala` spans: pass (C2).
- F-390's pointer aimed at P-182: pass (C12, rung D's step 1).
- F-369 without R-1323: pass (C10, the audit's tree has the base's code).
- F-444's pointer to F-282: pass (C16).
- F-447's "before the lattice's meet stops" and "as before" cut as history: pass (question 6).

## The routing writer's "Not in owed.md"

- The eight lead lines of "Pavol's answers" with no item left under them: pass. The batch 31, 33, 30, 32 and parallelism leads, "Before the switch-over:", the batch 10 lead and "For his review; nothing waits on them:" are all emptied by C75 to C89, and are moved word for word.
- **The four pointers fixed at PLAN.md:63, :373, :439 and :460: fail, coverage.** Those four are right. Other lines that point to moved lines are left:
  - :329 (climb batch 30's lead): "The review's findings 1 to 3 are items 80 to 82 under "Pavol's answers"". Items 80 to 82 moved (C77 to C79).
  - :336 (climb batch 32's lead): "items 86 and 88 under "Pavol's answers"" (C80, C81).
  - :345 (climb batch 31's lead): "the review's finding 2 is item 100 there" (C75).
  - :380 (climb batch 38's lead): "Two stay: judge-review.1 and W.skeptic.5", though judge-review.1 moved (C128).
  - :331, :339, :347 and :348: "Item 81 above", "Item 86 above" and "Item 100 above", in lines that the next block moves.
  - **Correction:** rewrite each lead to the lines that stay, as :460 was rewritten, and :380 to "One stays: W.skeptic.5".
- PLAN.md:96 rewritten to its open part: pass. `tests/TypecaseTypeOnlyElementWalk.fss` stands at `suite-compiled.tsv:198`, listed by `af20a4f29c` ("Step 7's list: TypecaseTypeOnlyElementWalk back under the one library").
- The line under "Work that can start now" for process findings 1, 3, 4 and 5 (:196): pass. It states each finding's proposal and its home, and invents no default.
- The F-433 marker left at `CLIMB-BATCH-38.md:895`, rung V's brief as sent: pass.
- The citations of moved headings left in the queue's part (a) and in INDEX: pass. They are settled items' homes as they stood, and `check-index.sh` passes.

## The sort's omission: finished PLAN lines that plan-moves.py does not list

**Fail, coverage.** These PLAN lines' own review-queue items are in part (a), "Settled at the triage of 2026-12-08". owed.md lists none of them. The routing report says "I moved every line whose review-queue item is settled", but they stay:
- PLAN.md:149, item 101 under "Pavol's answers": "Review-queue item 586". It is settled: "no, way 1a". The line also names open item 621 as context, which is likely why `plan-moves.py` does not list it.
- :331, N.worker.1 of climb batch 30: item 488, "yes, as landed".
- :339, fork W of climb batch 32: item 525, "confirmed".
- :347 and :348, L.worker.2 and L.worker.4 of climb batch 31: item 562, "the specification's reading on all three". :482, on the same item, moved (C127).
- :355, R-1059 of climb batch 31b: item 586. It is that heading's only line.

**Correction:**
- Move the six lines to PLAN-history, under the landing's heading and the heading each stood under, each with its item settled in part (a) as its reason.
- Then move "### Climb batch 31b, listed for his review" with its lead, which has no line left.
- Rewrite :70's clause "whether P-37 takes a third exception for R-528 and R-1059 is item 101 under "Pavol's answers"" to item 586's answer, no third exception (way 1a).
- For the coordinator: `plan-moves.py`'s test of a finished line misses a line whose own item is not the first it names (:149) and a line that names a PLAN item "above" beside its own review-queue item (:331, :339, :347, :348, :355). This is C163's kind.

## The failures of mech-1.md

- `record.py apply record.apply`, exit 1: `record.apply:63`'s heading `## The checker and the one library`, written for C8's new F-?1, governs the POSITIONS entries at :68 to :81 (C20, C24, C29, C30, C32), and POSITIONS has no such heading. The errors at :69 to :81 on provenance lines follow from that. Nothing is applied. Correction under C8.
- Information, not a failure: `words-subset.py` on the POSITIONS lines exits 1 for P-48, P-91 and P-182. These are rewrites, not cuts (C20, C24, C32), and are judged above. `plan-moves.py`'s one `LOOK` line, PLAN.md:46, stays with C51's reason.

## Counts

- Pass: 153 changes of owed.md (C1 to C164 but C4, C8, C10, C15, C16, C18, C33, C34, C35, C36 and C140); 6 lines of the entries writer's "Not in owed.md"; 5 lines of the routing writer's.
- Fail: 13 blocks, 17 failures:
  - coverage 4: C4; C8's apply; the routing writer's pointer fixes; the sort's omission.
  - fidelity 6: C16, C18, C33, C34, C35, C36.
  - form 4: C15; C16 twice; C35.
  - subject 1: C10.
  - direction 1: C8.
  - routing 1: C140.
