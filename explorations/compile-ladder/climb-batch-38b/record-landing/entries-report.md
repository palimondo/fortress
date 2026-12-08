<!-- The entries writer's report for climb batch 38b's record landing: each change of owed.md whose writer is `entries`, what was written for it, and why. -->

# The entries writer's report, climb batch 38b

The fix round's changes are in the section "The fix round" at the end. Where a change's text below differs from the files, that section gives the text that stands.

The files: `record.apply` (25 entry lines, one merge, one removal), `rows.rewrite` (3 rows), `clean.txt` (the 25 new lines), `cut-only.txt` (empty: no POSITIONS change only deletes words). The landing commit in every provenance line is `342b01da6`. Sizes are approximate, in characters.

## The changes

**C1, F-53.** Old: "its table reads `#crash none` (F-334: the checker's new order, which closed the crash in `Char`)". New: "its table reads `#crash none` (F-334, the checker's new order)". Every other sentence, the gate's figures among them, is unchanged. Meaning: unchanged. Added sentences: none.

**C3 and C22, F-71** (one block). About 1,210 to 1,990.
- Opening, old: "... the clause-binding form gives it on both paths, and the shorthand gives it on both only at a clause whose type is strictly below the variable's." New: "... the clause-binding form and the shorthand give it on both paths, and the binding form on neither." The limit moved to the body.
- The shorthand's sentence with "(F-440)" became the rebinding that F-440 held: the immutable unqualified variable other than `self`, a clause whose guard is a type, not a pattern, strictly below the variable's type; the limits R-1294 and the tuple of variables (read in the code, no run); the sentence on when a named binder is needed.
- "(R-1209, contested)" became "its reading the curator's to decide (R-1209)".
- "No test gates either refusal" became an evidence sentence: the three tests and `XXXTypecaseNarrowsToIntersection` for the refusal at an intersection; "no test gates the binding form's refusal".
- R-460, closed, dropped. Detail gained rung T's report, item 3, and the skeptic's finding 1.
- Meaning: changed where C3(b) found it false (a test does gate the refusal at an intersection, R-1294); the rest unchanged.
- Added sentences: the rebinding and its limits (question 2: which form a worker writes); "So a `typecase` over a variable needs no named binder ..." (question 2); the evidence sentence (question 4).

**C4, F-80.** Old: "An object expression is such a type too." (cut). New, in the sentence before: "F-88 says what a type provides, and F-442 how an object expression is checked as a provider." Meaning: unchanged. Added: the pointer (question 1).

**C5, F-88.** About 1,540 to 1,520.
- Old: "..., and it checks an object expression's `override`s as a named object's. A method declared beside such a declaration is still overload-checked without the bound (R-1302)." New: "... overrides it. F-442 gives its check of an object expression's `override`s." The R-1302 sentence moved to F-255 (C6).
- Detail gained rung O's report, item 2, for the conditional extension.
- Meaning: unchanged across the two entries. Added: the pointer to F-442 (question 1).

**C6, F-255.** About 2,180 to 2,860.
- Added: "`STypesUtil.providedAndOverridden` reads a declaration inherited through a conditional parent under the parent's conditions, so an `override` by the clause's bound overrides it (F-88, what an `override` overrides)."
- Old: "The checker's other readers of the `extends` clause ignore the condition, though none moved a result on the library: ..." New: "Two other readers of the `extends` clause ignore the condition, though neither moved a result on the library: ..." (R-1240, R-1252 kept word for word).
- Added: "The overloading check of each provider reads an inherited declaration at the trait's static parameters alone, without the condition, so it refuses a method that a generic trait declares beside one that it inherits under a conditional extension whose bound makes the two exclude, which walk runs (R-1302)."
- Detail gained rung O's report, items 2 and 5.
- Meaning: changed, from R-1107's close (`500cfd04c`) and R-1302's claim. "though neither moved a result on the library" is kept to R-1240 and R-1252 alone, since no source says whether R-1302 moved one.
- Added sentences: the override's reading (question 3: without it the "other readers" sentence is misread); the R-1302 sentence (question 2: run 3's rung C takes R-1302 beside R-1240 and R-1252).

**C7, F-225.** Old: "The methods' signatures keep `self` at the plain trait type `C[\X\]`, except in the overloading check's exclusion test (F-277). The Return Type check of a dotted method or getter redeclared below the trait reads each receiver as the type that declares it, so a narrower return type compiles (F-394)." New: "The methods' signatures keep `self` at the plain trait type `C[\X\]`, also in the Return Type check of a redeclared getter or dotted method (F-394, the return types of redeclared getters and dotted methods), but not in the overloading check's exclusion test (F-277)." Meaning: unchanged. Added: the pointer (question 1).

**C8, F-242.** Old: "(F-433), by reading, from R-744's own form, which prints the generic instance; no run of `Generator2`'s spelling." New: "(F-433): inferred by reading, from `tests/DottedStaticArgsPlainBesideGenericWalk.fss`, which prints the generic instance; no run of `Generator2`'s spelling." Meaning: unchanged. Added: none.

**C9, F-268.** About 2,100 to 1,980.
- Opening, old: "The code generator emits `Any` as a static argument in an `extends` clause, alone or as an element of a tuple or an arrow static argument." New: "The code generator emits an `extends` clause's static argument that is `Any`, a tuple type or an arrow type, also where such types nest in each other."
- The dispatch's sentence, old: "... compile and run, for a method call and a `typecase` at the instance, which read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java:2427-2429`), not the RTTI ...; a generic dispatch that reads that RTTI dies in its `lazyInit`, 'IllegalMonitorStateException', ..., on the base of climb batch 38b too (R-1300, ...)." New: "`Holder[\(Any, ZZ32)\]` and `Holder[\Any -> ZZ32\]` compile and run. A method call and a `typecase` at the instance run, since they read the class's interfaces; a generic dispatch that reads the instance's RTTI at a tuple or arrow static argument dies (R-1300)."
- The nested sentence moved up beside `Any`'s. `XXXTupleStaticArgDispatchCompiled` joined the Tests.
- The skeptic's section is cited by its one heading, "The first launch" (see "Not in owed.md").
- Meaning: unchanged. Added: none; the dispatch sentence is shortened.

**C10 and C24, F-342** (one block). About 2,730 to 3,520.
- Old: "... (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`; walk binds the taken numeral at its own default, R-1296); ..." New: "... (`LiteralDefaultResultCompiled`, `either(true)` a `ZZ64`), where walk binds the taken numeral at its own default, its answer the curator's to decide (R-1296); ..."
- Old: "is that infinity, with no error (R-980, contested, the curator's to decide)". New: "is that infinity, with no error, the curator's to decide (R-980)".
- Added from F-440: "Against the one library, the checker types a numerals' array literal at its numerals' narrowest default, only where every element is a numeral and no static argument is written; a literal with a typed value or a negated numeral among its elements is refused at a `ZZ32` array type, as `[k 2 3]` or `[-1 2 3]` (R-1295). A declared element type that is not the numerals' default, as `g: RR64[3] = [0 1 3]` or `q: QQ[2] = [0.5 1.5]`, is refused, which walk binds, its answer the curator's to decide (R-1151). These literals are typechecked only, since the code generator has no case for an array literal (R-1245)."
- Source gained `impls/Misc.scala`, `numeralsAtDefault`; Tests gained the three one-library tests; Detail gained rung T's report, item 2.
- Meaning: changed where F-440 understated R-1151 ("wider than the default" becomes "not the numerals' default", with the `QQ` case), and by R-1295's limit.
- Added sentences: the array literal and R-1295 (question 2: which literal a worker writes); R-1151 (question 2: what to ask the curator); "typechecked only" (question 3: without it a reader takes the literals as compiled and run).

**C11, F-380.** Old: "So do the numerals that end a `try`, with a `finally` clause or without one, after a local declaration too, ... A `try`'s `finally` clause is checked at `()` and gives the `try` no type (`compiler_tests/TryFinallyValueCompiled`)." New: "So do the numerals that end a `try`, with a `finally` clause or without one (F-440, the `try`'s type), after a local declaration too, ..." The last sentence is cut. Meaning: unchanged. Added: the pointer (question 1).

**C12, F-394.** About 1,670 to 1,890.
- Opening, old: "... checks the return type of a getter declared in a trait or an object against the getter that it keeps from being inherited." New: "... checks the return type of a getter or a dotted method that a trait or an object redeclares at the same parameter types against the declaration that it keeps from being inherited."
- "A dotted method so redeclared is checked the same way, ..." folded into "So a narrowing getter or dotted method below a self-typed trait compiles, and a widening one is refused, a getter also where its return type is inferred."
- Old: "An object expression's getter or dotted method is checked so too, its own receiver read as its type; the code generator then stops at 'Can't compile ObjectExpr' (R-375)." New: "... its own receiver read as its type (F-442, the object expression as a provider)." R-375 is F-442's.
- Added: "Limits: walk does not check the pair, and runs a getter or dotted method that widens the inherited return type (R-1305)."
- Meaning: changed by R-1305's limit only.
- Added sentences: the R-1305 limit (question 2: a test that passes under walk does not show the rule held).

**C13, F-396 split; F-34 and P-33 repointed.**
- F-396, about 4,260 to 2,430: it keeps the jars, the two sets of run-time classes, the payload classes and the tests. In place of the list: "F-?1 gives where such a run still dies or the checker refuses it." Detail keeps the first run's report and the walls rung's "What changed and why" ("which now run" becomes "which run").
- New entry, F-?1, under "The checker and the one library", about 2,710: "**Against the one library, a program on the compiled path can still die at run time, or be refused by the checker, where walk runs it.**" Its body is F-396's list word for word, but for two changes. The R-1151 clause gains "its answer the curator's to decide (R-1151; F-342, a numeral's default)". The rehearsal's sentence opens "These walls stand one behind another: ...". It also gains an evidence sentence (question 4) and the walls' detail.
- F-34: "(... the switch-over rehearsal, F-396)" and "such a class can stand between the library's jars and a run (F-396)" now point to F-?1. "so a refused declaration turns the gate red (F-396)" stays on F-396.
- P-33: "Why: those walls stand one behind another (F-396)" becomes "(F-?1)". Only the number changed. The decision is the same before and after: the work follows phases 3 to 6 in the order approved. Its reach is the same: the rest of the switch-over, microGPT's slice first. Its requirement is the same: each wall met as one rung with its own test on `main`, under the gate. Not cut only.
- Meaning: unchanged.
- Added sentences: the pointer in F-396 (question 3); the evidence sentence in F-?1 (question 4).

**C14, F-400 split into F-147.**
- F-400, old: "Under walk an object's override hides the inherited declarations that it overrides and keeps the others of its name, as the compiled path does; an override with static parameters of its own overrides those inside its declared domain, save in a trait where its bound names a type (R-1291) (...)." This is cut. "the checker's refusals of an `override` are F-88's" becomes "..., and walk's reading of one is F-147's."
- F-147 gains: "An object's `override` hides the inherited declarations that it overrides and keeps the others of its name, as the compiled path does. An `override` with static parameters of its own overrides the inherited declarations inside its declared domain, save in a trait where its bound names a type, where it overrides nothing (R-1291)." "Gated by `tests/Override*Walk.fss`" gains "`OverrideKeepsOtherOverloadsWalk.fss` among them", and its Detail gains the second skeptic's section.
- Cut from F-147: "The `fortress-repo` skill gives the rule's cases (`references/interpreter.md`, "What walk checks")."
- Meaning: unchanged. "where it overrides nothing" is R-1291's claim.
- Added sentences: the two walk sentences moved (question 2); the pointer in F-400 (question 1).

**C15, F-405.** About 2,640 to 2,950.
- Old: "..., as a call of a top-level generic function does." New: "..., as a call of a top-level generic function does (F-433, a call that writes static arguments)."
- Cut: "Where a plain method shares the name with a generic one, a call that writes static arguments leaves the plain one out and chooses among the generic methods' instances that take them (`tests/DottedStaticArgsPlainBesideGenericWalk.fss`)."
- Added to the assumed receiver's sentence: "; a generic method that is the only one of its name stops on such a receiver (R-922)".
- Added: "Limits: walk refuses at load a generic dotted method beside a plain one of its name whose parameter type is a trait inside the generic method's declared domain, as `g[\U\](x: U)` beside `g(x: Number)` (R-1289)."
- Detail gained the first skeptic's section.
- Meaning: changed by the two limits, R-922 and R-1289.
- Added sentences: R-922 (question 2: which call form to use); R-1289 (question 2: which overloads to declare).

**C16, F-408.**
- Old: "The code generator casts `self` where the chosen declaration takes a listed type (F-377), and the one library's calls on `self` in `QQ` take `Ratio`'s declarations." New: "The code generator's call of the chosen declaration on `self` is F-377's (the casts of `self`)."
- Old: "... of its set (R-1286)". New: "... of its set, its repair the curator's to decide (R-1286)".
- Old: "... reports the set (`compiler_tests/XXXOverrideReturnTypeTieNoValueCall`, R-1292)". New: "... reports the set, its repair the curator's to decide (R-1292, `compiler_tests/XXXOverrideReturnTypeTieNoValueCall`)".
- Meaning: unchanged. Added: the pointer to F-377 (question 1).

**C17 and C23, F-417** (one block). About 2,250 to 2,950.
- The compiled nested binding keeps its words; its inline test cite moved to the Tests.
- Added from F-440: "The compiled checker reads a tuple pattern nested at an element of static type `Any` as reachable, and one at an element whose type excludes a tuple, as `ZZ32`, as unreachable."
- Added: "Limits on the compiled path: a nested pattern of one parenthesized typed name, as `(ZZ32, q: (s: String))`, is refused by the checker, where walk binds `s` (R-1301)." The existing code generator limits (R-964, R-1064, R-1067) follow it.
- Tests gained `TypecaseNestedPatternNameCompiled`, `TypecaseNestedTupleUnderAny` and `XXXTypecaseNestedTupleExcluded`. Detail gained rung M's and rung T's reports.
- Meaning: changed by R-1301's limit.
- Added sentences: reachability (question 2: which pattern a worker writes); R-1301 (question 2).

**C18 and C20, F-429 with F-439 merged in.** About 2,870 to 3,530.
- Old walk sentence: "Under walk, the overloads of one name that two imported apis declare are checked as one family only where an api declares the name more than once; an api's single declaration is compared with none, so ... (R-1147) ... (R-1267), walk running one body by no rule." New, from F-439, stated once: where the unit refers to the name, the joined set (`BuildTopLevelEnvironments.for_RewriteFnOverloadDecl`) checks the unit's own pairs with every declaration as a cover; an api's single declaration is compared with none (`BuildTopLevelEnvironments.java:179`), so the R-1147 and R-1267 cases load; checking it refuses QuickCheck and two team tests (R-1287, R-1288); where the unit never refers to the name, its own set is checked alone (R-1146).
- Old: "the walk claims are observed, with no test". New: "the walk cover by `tests/ImportedCoverMeetRuleWalk.fss`, and walk's departures by `tests/XXXImportsDuplicateSignatureWalk.fss`, `XXXOnDemandImportsMeetWalk.fss` and `XXXImportedCoverExportedWalk.fss`; the `AplCore` run is observed, with no test."
- Detail gained rung V's sections 1 and 6.
- `merge F-439 into F-429` removes F-439. Its search: `git grep -w F-439` finds only `climb-batch-38b/RECORD.md:141` and `reviews/batch-38b-review.md` (lines 29, 167, 404), both history.
- Meaning: changed where C18(a) found it false; the rest unchanged.
- Added sentences: the joined set (question 2); R-1287 and R-1288 (question 2: why R-1147 waits); R-1146 (question 2).

**C19, F-433.** Old: "... walk runs a top-level and a dotted call so (`interpreter/evaluator/values/OverloadedFunction.java`, its factory of instances; `DottedMethodApplication.genericOverloadsAt`) ..." New: the same, with "; `tests/DottedStaticArgsPlainBesideGenericWalk.fss`" added in the parentheses. Old departures: "... (R-1257); walk runs the generic instance at both (`tests/DottedStaticArgsPlainBesideGenericWalk.fss`), but runs the plain functional method at a call of a functional method (R-1290)." New: "... (R-1257); walk runs the plain functional method at a call of a functional method (R-1290)." Meaning: unchanged. Added: none.

**C21, F-440.** About 2,240 to 640.
- New line: "**The compiled checker types a `try` by its block and `catch` clauses; its `finally` clause is checked at `()` and gives the `try` no value.** So a `finally` clause's value is never the `try`'s, and a `finally` clause whose type is not `()` is refused, 'A finally clause has type ..., but it must have () type.', as `try.tex` asks of its block. Evidence: read in `scala_src/typechecker/impls/Misc.scala`, the `STry` case, and observed in `compiler_tests/TryFinallyValueCompiled`, a link and a run with the block's value and a numeral at its end. Detail: `compile-ladder/rung-checker-expressions/REPORT.md`, "What changed and why", item 1."
- Moved out: the narrowing (to F-71), the nested pattern (to F-417), the array literal (to F-342).
- Cut: `outcome`'s scope and R-1297; R-837. The searches, run before the cut:
  - A grep of `Library/` and `ProjectFortress/LibraryBuiltin/` for `outcome` finds it only in comments and doc comments (see "Decisions not taken", item 5).
  - The tests and rows hold the claims: `EnsuresOutcomeBound`, `XXXOutcomeOutsideEnsures`, R-1297, R-701, R-837.
- Meaning: unchanged for what stays. The cuts lose no fact; the history keeps the line.
- Added sentence: "a `finally` clause whose type is not `()` is refused" (question 2: a worker who writes a value in a `finally` clause meets it). Its ground is rung T's report, item 1 (`checkExpr(b, Types.VOID, errorString("A finally clause"))`), and the review's section 5 (the team's `XXX9af.test`, respelled to that message).

**C25, F-441: removed.** Its search: `git grep -w F-441` finds only `climb-batch-38b/RECORD.md:143` and the review (line 37, line 169), as history. R-1299's claim holds each of its claims. F-106 gains the pointer (C27). Its rule of work goes to the skill writer (C68).

**C26, F-442.** Old: "is no longer a way around the overloading rules". New: "is no way around the overloading rules". Meaning: unchanged. Added: none.

**C27, F-106.**
- Old: "A wrapped method with a type that has no Fortress counterpart makes it refuse the whole import (R-368)." New: "A wrapped method with a type that has no Fortress counterpart has the whole import refused: by the import itself where a public method's type is of another Java package, as `Class<?>`, `java.util.List<?>` or `java.io.File`, and otherwise by the generator, as for a type of the helper's own package (R-368). A refused import also fails every later link in the same JVM, so a gated test of such a refusal fails every compiled test after it in its track (R-1299)."
- Evidence gained: "and the import's own refusal in compiles of climb batch 38b's rung M and its skeptic (`compile-ladder/rung-codegen-fields-verification/REPORT.md`, "R-1250")".
- Meaning: changed to R-368's rewritten claim. "public" is kept because rung M's report, section "R-1250", found that a package-private method over `Class<?>` reaches the generator, not the import.
- Added sentences: the R-1299 sentence (question 2: which test a worker writes); the evidence (question 4).

**C32, row 1290.** Notes, old: "F-433's rule, a call that writes static arguments reaches only the declarations whose static parameters take them, is the coordinator's reading, ..." New: "The rule that a call that writes static arguments reaches only the declarations whose static parameters take them is the coordinator's reading, ..." Meaning: unchanged.

**C33, row 1301.** Notes, old: "that binding is F-417's default, which the curator has not decided". New: "that binding is the rung brief's default (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1), which the curator has not decided". Meaning: unchanged.

**C34, row 1305.** Notes, old: "by the Return Type Rule (F-394), 'For m, ...". New: "by the Return Type Rule, 'For m, ...". Meaning: unchanged.

**Not mine, kept:** C2 (F-240), C28 (F-369), C29 (F-325), C30 (F-399) and C31 (POSITIONS): the sort found nothing owed, and I found nothing to add. F-438 is kept as it is; see "Decisions not taken", item 1.

## Not in owed.md

- Rows that name a POSITIONS entry, the sort's omission, which the checker found (check.md, "The sort's omission: rows that name a POSITIONS entry"). A row names no `F-N` or `P-N` ("What an entry is"). In `rows.rewrite`, each decision's number gives way to its substance in words:
  - R-1151 and R-1295: "P-173" becomes "the numeral rule".
  - R-1296: "P-173's narrowest default; P-173 gives" becomes "at their narrowest default; the numeral rule gives".
  - R-1289: "(P-45)" becomes "which overloads that differ in static parameters may".
  - R-1292's claim: "which P-60's clause types" becomes "which the tie rule types".
  - R-1304: "P-26 reads it as the language's rule" becomes "a rule the team states in its checker is the language's"; "which a release omits (P-96)" becomes "which a release build hides".
  - Meaning: unchanged in each.
- F-268's citation "its `SKEPTIC.md`, "Findings and what I did" of the first launch" now reads "its `SKEPTIC.md`, "The first launch"". The heading "Findings and what I did" occurs twice in that file (under both launches), so the old citation does not resolve. "The first launch" occurs once.
- No split or merge beyond those that owed.md lists.

## For the skill writer

- `.claude/skills/fortress-repo/references/compiler.md:177`: "In an object expression, it checks no getter or dotted method against the inherited one, so `fortress typecheck` accepts a pair there that breaks the rule (ledger R-1097). Check such a pair against the rule yourself." This is false against F-394 and F-442.
- `.claude/skills/fortress-repo/references/compiler.md:177`: "The checker refuses a narrower return type where an object redeclares an abstract dotted method of a self-typed trait at the same parameter types (ledger R-1094; ...)". This is false against F-394 and F-225.
- `.claude/skills/fortress-repo/references/compiler.md:90`: "Where a tuple's element type, or an arrow's parameter or result type, there is itself a tuple or an arrow type, ..., the code generator crashes (ledger R-1158)." This is false against F-268; its limit is now R-1300.
- `.claude/skills/fortress-repo/references/compiler.md:135`: "If a type has no Fortress counterpart, it fails the whole import". This names the generator alone, against F-106 (R-368).
- `.claude/skills/fortress-repo/references/sources.md:1514` ("... and fails at some constructs that walk runs. F-396") and `:1520` ("the list of what fails against the one library, ledger R-1091, ... F-396"): both mean the walls, which moved to F-?1 (F-443 once applied). Repoint them to F-443.
- `.claude/skills/fortress-repo/references/compiler.md`, "Natives": the generator wraps "every method ... except a method declared `private`". This is less exact than F-106, which also names the skips of constructors, static initializers and methods with a `byte`, `short` or array type. The cold reader found the two out of line.
- The rule of work that F-441 carried: a gated compiled test does not assert a refused Java import, since the refusal stays in its JVM (R-1299). The home is `.claude/skills/fortress-repo/references/tests-writing.md` (owed.md, C68).

## Terms

- **declared domain** (F-147, F-405): a generic declaration's domain as its declared parameter types and the bounds of its static parameters give it, the term of the overloading chapter that walk's readers use (`OverloadedFunction.validOnDeclaredDomains`); the skill does not define it.
- **provider** (F-80, F-88, F-394, F-442): a trait, object or object expression, read as the type that provides a set of methods, as the traits chapter and the overloading chapter use it.
- **narrowest default** (F-342, F-?1): of the numerals' default types (`ZZ32`, `ZZ64`, `ZZ`, `RR64`), the narrowest one that holds every numeral of a group.

- **numeral rule** (R-1151, R-1295, R-1296): the rule that a numeral converts where its place fixes a type, and otherwise takes its default. The rows now name it in words.
- **tie rule** (R-1292, F-408): the rule that types a call with several most specific declarations under a closed trait.
- **closed trait**, **cover** (F-408): a trait with a `comprises` clause, and one type's values all being values of another.
- **import alias** (F-429), **`comprises { ... }`** (F-225), **trait constraint** (F-255), **held tie** (F-53), **rung**, **manifest** (F-53, P-33): terms the cold reader lacked.

## Decisions not taken

1. F-438's "(F-396)" stays on F-396. owed.md (C13) lists it among the pointers to repoint. But the pointer means "a reduction over a zip of two lists runs against the one library". That is a run that now works, and F-396's Detail keeps it ("for a reduction over a zip, ... which run"). It is not a wall that F-?1 holds. Alternatives: repoint it to F-?1, or to F-396 with words ("F-396, the runs against the one library").
2. F-71's opening says that the shorthand gives the type "on both paths". The compiled limit is in the body, as C3(a) asks. Alternative: "the shorthand on both paths at a clause below the variable's type", which puts a limit back in the opening.
3. F-440 keeps "gives the `try` no value" from owed.md's wording. The old F-380 said "no type". Alternative: "no type", which is less exact, since the `try` does have a type.
4. F-?1's opening is "Against the one library, a program on the compiled path can still die at run time, or be refused by the checker, where walk runs it." "still" marks the present state against the walls that were passed, not a change. Alternative: drop "still".
5. owed.md (C21) says that the library's `outcome` lines are four, all in comments. A grep finds more: `Library/String.fss:97`, `:114`, `:172`, `:191`, `:379`, `:403`, `:559`, and `Library/FortressLibrary.fsi:2644`, beside the four named. All are in comments, so the cut's ground holds. The count is not written into any entry.

## Questions for the curator

None.

## The fix round

The checker's failures (`check.md`), each fixed as it corrects:
- **C3, F-71 (form).** The `instanceOf` sentence moved into the Limits sentence, after R-1294.
- **C6, F-255 (form).** The override sentence is now "`STypesUtil.providedAndOverridden`, which decides what an `override` overrides, reads the condition (F-88)."
- **C9, F-268 (fidelity).** "since they read the class's interfaces (`runtimeSystem/InstantiatingClassloader.java`, read in the code)".
- **C13, F-?1 and F-396 (fidelity, fidelity, form).**
  - The rehearsal's sentence is back to F-396's old words, with "its `FORTRESS_LIBRARY=one` selector" for "its selector".
  - The evidence now reads "observed in runs, at each row's reproducer where it has one; R-1283 has none, and no program shows R-995; the rehearsal observed in its scratch tree."
  - "still" is cut from F-?1's opening and from F-396's pointer. This settles decision 4.
  - The coverage point on the skill's `sources.md` is under "For the skill writer".
- **C14, F-147 (fidelity).** The R-1291 sentence now reads: "... save in a trait where its static parameter has a bound, as `k[\U extends Number\](x: U)`: there it overrides nothing, yet walk loads it and a call runs the inherited declaration (R-1291)."
- **C21, F-440 (form).** The body no longer restates the opening. It now reads "A `finally` clause of another type is refused, 'A finally clause has type ..., but it must have () type.' (`compiler_tests/XXX9af.test`), as `try.tex` asks of that block."
- **C23, F-417 (fidelity).** The nested pattern is reachable "at an element whose static type is no tuple type and does not exclude a tuple, as `Any`", with "(`getTypeAndIdTyList`, read in the code; tested at `Any` and `ZZ32`)".
- **C26, F-442 (form).** "still" is cut.
- **C27, F-106 (direction).** The R-1299 sentence is cut. The R-368 sentence now ends "each with its own message (R-368; a refused import also fails the later links in its JVM, R-1299)". In C27 above, read this as the added text. Its meaning line holds.
- **The sort's omission, rows that name a POSITIONS entry (direction).** Done in `rows.rewrite`; see "Not in owed.md". All six rows stay within the template's limits: the longest row line is 1,193 characters, and no notes cell reaches 690.

The cold reader's passages, in the entries that this round changed beyond a citation. F-53, F-242, F-34 and P-33 changed by a citation alone, so they stay as they are.
- **F-71.**
  - The opening said the shorthand gives the type on both paths. It now says only what holds at every clause: "only the clause-binding form gives it at every clause on both paths".
  - "unqualified" is now "written as a name with no api before it".
  - "meet ... is an intersection" is now "a clause whose type is neither below nor above the variable's, so that their meet is an intersection".
  - The binding form's refusal now gives its phase and message: "both refuse `typecase rp = p of`, 'Variable rp is not defined'". Source: `rung-exclusion-remainder/REPORT.md` section 15.
  - Walk's shorthand is now stated, "observed at a trait type and at an arrow type". Source: the same section, and R-460's last notes.
  - The Detail heading is quoted as it stands. "whose fix `JUDGE.md` upholds" now says what the judge upheld.
- **F-80.** "It checks every operator" is now "The checker checks every operator by the Meet Rule". Left:
  - The Meet Rule's statement, a term of the language (see "Terms").
  - "the context's signatures": F-43 holds the memo.
  - The `XXX` tests: `tests-writing.md` answers it, as the reader found.
- **F-88.**
  - "repeats in its parameter types" is now "redeclares at the same parameter types".
  - The `by` is placed at the front: "By `STypesUtil.providedAndOverridden` it refuses ...".
  - The conditional override gains R-1107's example.
  - Left: "immediate supertypes'", the traits chapter's word. Also left: when one declaration overrides another on the compiled path. F-408 holds the override clause's limit, and no source of this round states the compiled rule apart from it.
- **F-255.**
  - "read as before" is now "read as an unconditional parent, at every instance".
  - "at the trait's static parameters alone" is now "with only the bounds that the trait's static parameters declare, without the extension's `where` clause".
  - Left: the `throws` sentence's place, the base's text, which this round did not change; R-781 holds it. "as `TypeAnalyzer.ancestors`" names an example, as its row does.
- **F-268.**
  - "the object has the type of that instance" is now "an object that extends `Holder[\((String, ZZ32), ZZ32)\]` has that instance's type".
  - The generic dispatch gains R-1300's example call.
  - "Observed in runs ..." is now scoped to "The array types".
  - The skill conflict (`compiler.md:90`) is under "For the skill writer".
- **F-342.**
  - "refused at a `ZZ32` array type" is now "refused where it is bound at a declared `ZZ32` array type ..., which walk binds".
  - "its answer the curator's to decide" is now "which path is right is the curator's to decide", for R-1296 and R-1151.
  - Left: the four numbers and P-174's limits, which F-407 holds; the entry's many parts, all under one opening, a numeral's default, where C24 placed the array literal.
- **F-380.** Left: whether a `case` or a `try` at a declared type converts in place, "an `if`'s other branch", and "numeral joins". These are the base's text, which this round did not change. The cited reports (`rung-numeral-block-end/REPORT.md`, "What changed and why") hold them, and no source read in this round settles a rewording.
- **F-394.** "the declaration that it keeps from being inherited" is now "the inherited declaration that it hides". The skill conflict is under "For the skill writer". Left: `NN32`'s getters, the base's text; F-53's count rests on it.
- **F-396.** "under the selection" is now "under `FORTRESS_LIBRARY=one`". `F-?1` is the apply file's placeholder; `record.py` writes F-443 in every line.
- **F-?1.**
  - The `assert` clause is now "'AbstractMethodError', since its varargs array defines no `map` at `Generator`'s signature (R-1140)".
  - R-1279 is now "since a class made from a tuple's run-time type names the tuple `ConcreteTuple`".
  - "a list's or a pure list's" is now "a `List`'s or a `PureList`'s ..., typed at `Indexed`'s".
  - R-1277 is now "a numeral at a parameter whose trait type the numeral's default extends, as `AnyIntegral`, beside a declaration that a coercion reaches, 'Ambiguous coercion'".
  - R-995 is now "its RTTI names the trait's interface and its descriptors name the carrying class, so a static argument inferred from a value's run-time type makes another instance; no program shows it yet". Its evidence no longer claims a run.
  - "selector" is now named. "Before `main` had ..." stays, since the checker restored the old words, and it dates the rehearsal, which is the entry's evidence.
- **F-147.**
  - The direction is now stated: "so the `override`'s parameter types are the wider ones".
  - "where its bound names a type" is now "where its static parameter has a bound, as `k[\U extends Number\](x: U)`".
  - Left: the generic-instance exception on the compiled path, and "once, at its declaration" against `interpreter.md`. These are the base's text, and no source of this round settles either.
- **F-405.** Left: R-1271's case against the hiding by equal bounds, and "alone or beside others". These are the base's text; R-1271 holds its case.
- **F-408.** Left: every point, since all stand in the base's text, which this round changed only by pointers and by cutting the `self` casts. The cited reports hold the decision order, the three cases and "cover".
- **F-417.**
  - "no name of its own" is now "no name of its own before the pattern, as `p:` in `p: (s: String, ZZ32) =>`".
  - "under an element named `_` too" is now "also where the element itself is named `_`".
  - Left: the opening's "on both paths", since the opening holds no limit and the limits stand in the body. Also left: "the pattern's one name", the base's text.
- **F-429.**
  - The tense of R-1287 and R-1288 is now "Were walk to check that single declaration, it would refuse ...".
  - "against the others" is now "compares the declarations of an imported overloaded name", as rung V's report, item 4, gives it.
  - Left: the import alias, a term (see "Terms"); the entry's many parts, all under one opening, an import's place in the overload set, where C20 merged F-439.
- **F-433.** R-1290 is scoped: "at a call of a functional method that writes static arguments". Left: "the type group's checker" and the status of the coordinator's choice, the base's text and the record's form for a choice made without the curator's word.
- **F-440.** The test's account is now "a typed binding takes the `try` block's value and an untyped `try` that ends in a numeral binds a `ZZ32`". Source: rung T's report, item 1.
- **F-442.** "its own receiver read as its type" is now "... read as the object expression's own type". The skill conflict (`compiler.md:177`) is under "For the skill writer".
- **F-106.** The two refusals now differ "each with its own message". Left: whether a `builtinPrimitive` binding counts as an `import java`, which `compiler.md`, "Natives", answers, as the reader found.
