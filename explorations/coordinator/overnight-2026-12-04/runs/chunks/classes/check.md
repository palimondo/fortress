<!-- The checker's report on the re-sort chunk "classes", 2026-12-04: for each of its 28 entries, fidelity against the record at a8e937ab8 (unchanged at 54cd5a759) and the sources, the cold reader's answers against the source meaning, coverage of every claim of plan.md, the rule checks of resort.md, and what each new text adds; nothing was run but greps and reads. -->

# Check of the chunk "classes"

Sources read: each entry's line in `FACTS.md` (no change to FACTS or the ledger since the assessment's `a8e937ab8`), `plan.md`, `assessment.md`, `proposals.md`, `proposals.apply`, `proposals.rewrite`, `proposals.add`, `splits/`, `repoint.md`, `concepts.md`, `cold-read.md`, each row named, and where a claim changed or the reader stumbled, the report section or the code. Classes: **coverage** and **rule** (resort.md, "The checker's part"); **concept**, **wording** and **uncertain** (check.md). A rule failure is owed to the fix round.

## Verdicts

| entry | verdict |
|---|---|
| F-22 | coverage (a mechanism sentence dropped unaccounted); wording |
| F-23 | pass |
| F-39 | wording (the compiled path's substitution; "no code reads it" narrowed); concept (RTTI, descriptor) |
| F-88 | wording ("equal parameter types included" reads both ways) |
| F-226 | pass |
| F-267 | wording ("at the base") |
| F-320 | pass |
| F-325 | wording (a dropped condition: "overloaded" method on an assumed receiver; list reads as closed); concept (`DefaultTraitMethods`, mild) |
| F-338 | concept (a worker's choice) |
| F-391 | wording (the prelude-name search; the special arrow); concept (a worker's choice) |
| F-392 | pass |
| F-393 | wording (R-983's pointer reads as fixed) |
| F-394 | wording (pointer words for P-146/P-157; "the count" dropped) |
| F-409 | wording (R-?2's claim); concept (descriptor's two senses) |
| F-362 | kept line pass; new entry: rule (two claims in its opening, an unmarked worker's choice, and the skill already holds the decision) |
| F-363 | coverage (claim 5's "only the subscript is tested" limit); wording ("these forms" antecedent, "writes" for "may write", "a parenthesised call") |
| F-369 | wording ("their tuple type"; "against each name's type"); concept (a worker's choice) |
| F-372 | wording ("Both readings" unnamed; the two-path case against the code generator's choice); concept (a worker's choice) |
| F-378 | pass |
| F-387 | wording, through F-363 (its claim 3's "may write" became "writes" with a new antecedent) |
| F-398 | pass |
| F-399 | pass |
| F-400 | pass |
| F-406 | wording ("a call with no arrow, the checker's type for a call"; "a default of the plan"); concept (fork, a batch plan's default) |
| F-414 | pass |
| F-416 | kept line: concept (the front end); new `dim` entry: pass |
| F-368 | concept (paste); the skill sentence it contradicts is missing from `concepts.md` (rule, below) |
| F-181 | pass |

Files: R-1089's rewrite, rule (a decision's substance lost); R-?2, wording; `concepts.md`, rule (two false skill sentences missing, one "missing" line false); `repoint.md`, rule nit (one line number). Details below.

## Per entry

### F-22
- Fidelity. Dropped without a line in `proposals.md`: "The link step rewrites such a reference to the component only when the repository names it". R-320 does not hold it (its notes give the two names and `whoIsImplementingMyAPI`, not the link step). It is the route by which "The missing step is the component repository's" covers the files compiled one by one; without it a worker who repairs R-320 may take the code generator's naming for a second place to repair. **Coverage.** Restore it after "... the declaring class after the component".
- Claims 7 (the report's two repairs) and 8 (the workaround) leave as `proposals.md` says; R-320 holds the workaround. No live file cites F-22 for either (`review-queue.md:440`, `:444` and `spec-html/answers-2026-11-15.md:97`, `:505` cite the gate and the naming rule).
- Comprehension. The reader read the fact right. `LinkShell` was unknown to it. **Wording** (this entry alone): "the `alink` or `clink` command of `linker/LinkShell.java`". "walk refuse the program before any code is generated" (walk generates no code), mild: "refuse the program at link or at load".

### F-23
- Fidelity: pass. The added evidence sentence is R-359's ("which productions consume it was not traced"; probe in the history; `NEGATIVE-BOUNDED`).
- Comprehension: right. "unambiguous name" is in `concepts.md`; "rung" is not (see Concepts).

### F-39
- Fidelity. The opening's "no code reads it at run time" now stands in the compiled path's sentence only. Source, `perf-probes/nat/opr-kind-history.md` section 3: "No site was found, interpreter or compiled path, where an operator argument is dispatched on, compared, or type-tested at run time ... baking the operator's name into the mangled class/method name, once, at instantiation ... on both paths". So the source says it of both paths, and says the compiled path writes the name into class and method names.
- Comprehension. The reader could not tell whether the compiled path substitutes the operator into the methods at all (its readings a and b): the opening says "on both paths" and the body says only that the class name carries it. **Wording**: "The compiled path writes the operator's name into the mangled names of the instantiation's class and its methods, once, as it instantiates; the operator has no descriptor, where a type or a size has one (P-41). On neither path does code read the operator at run time."
- The added "The compiled checker's abstract-method check does not substitute it (F-267)" is a limit of the opening (group O55): pass. "only test files declare one" for "nine": verified (12 by a strict grep; the other hits are commented, `Library/incomplete/`, or test folders; `CompilerLibrary/FortressLibrary.fsi:2014` is inside `(* *)`).
- **Concept**: RTTI and "descriptor", which F-409 uses for a JVM method descriptor in the same chunk (see Concepts).

### F-88
- Fidelity: the moved claims of F-400 (4, 6, 7) are here with `XXXOverrideNothingCompiled` and the report pointer; "(F-147)" is walk's refusal (F-147's opening). Pass.
- Comprehension. "equal parameter types included" was read two ways, and decides whether `override` may be written at an inherited declaration's own parameter types. Source: `rung-override-compiled/REPORT.md`, "What changed and why", "The checker (fork O2)": "Equal parameter types override nothing"; F-147, "not all are equal". **Wording**: "It refuses an `override` that overrides no inherited declaration by `STypesUtil.providedAndOverridden`, and so one at an inherited declaration's own parameter types, which overrides nothing, as the traits chapter does and as walk does (F-147): ...". Optional, for R-1107's sentence the reader also could not place: "an `override` that overrides an inherited declaration only once a conditional extension's `where` clause bounds its parameter, which walk runs (R-1107)".

### F-226
Pass. Only R-561 and R-627, both `FIXED`, are cut; the named tests hold the properties.

### F-267
- Fidelity: "a subtrait" to "an object below the trait" holds by the code: `AbstractMethodChecker.check()` visits `ObjectTraitIndex` entries (`checkObjectDeclaration`) and object expressions; the match is `meth2.name == meth.name`. Pass.
- Comprehension: "read in the code at the base" has no meaning in a standing entry (the skill's "base" is a worker's start commit). **Wording**: "Evidence: read in the code (R-?1 gives the commit); observed by two probes, which were not kept; no test holds it."

### F-320
Pass. Claim 5, removed: F-34 holds 0 refused over the fourteen components; no live file cites F-320 for the measurement (`sources.md:1052`, `:1059`, `PLAN.md:81`, `:123`, `review-queue.md:656`, `:659`, `:849` cite the closures and the refused forms). The reader's points ("guards", the verbless opening) are mild and it read them right.

### F-325
- Fidelity. Old: "a partial call of an overloaded method whose receiver is an assumption too". New: "The other partial calls stay refused: ... with an assumed receiver". The condition "overloaded" is dropped. Sources: `compiler_tests/XXXAsIfPartialReceiverCompiled.fss` ("A dotted call of an overloaded method on an assumed receiver, with an argument that is not an assumption"); `compiler.md:63` and `:70` (compiled "where every argument is an assumption or `T` has one method `m`"; refused "where `T` overloads `m`").
- Comprehension. The reader could not tell when an assumed receiver compiles, from exactly this sentence; and took the list as closed, though `compiler.md:77` refuses a partial assumption at an overloaded function of another component. **Wording**: "The other partial calls stay refused, among them: of a functional or dotted method, of an overloaded method whose receiver is assumed too, or with a functional method in their own dispatch (R-818); ...".
- Incoming from F-391 (claims 4, 5) with both tests and the report pointer: pass. "a binding takes a tuple under an assumption apart" as a property: `tests/AsIfTupleWalk.fss`'s comment states it as the specification's reading. Pass.
- **Concept**, mild: `DefaultTraitMethods` (compiled area part).
- For the judge: the other-component refusal ('Can't compile a type assumption at a call of an overloaded function of another component yet', `CodeGen.java`) names no row; not this chunk's to file.

### F-338
- Fidelity: claim 3 kept against the map; the choice is `rung-api-method-index/REPORT.md`, "Decisions" 5 ("`CodeGen.firstSupertraitMethods` left as it is"). Pass.
- Comprehension: "may a later worker remove it?" **Concept**: what "a worker's choice" means for the next worker (see Concepts). Mild wording: name the test's folder, `compiler_tests/TraitTableApiTraitCompiled`.

### F-391
- Fidelity: claims 4, 5 moved to F-325; F-352's claim 8 taken here, with "Decisions" 4 ("The trait table's search stays (fork R1's default) ... it goes with the prelude"). Pass. The map's receiver was F-372; the runtime chunk's `proposals.md:12` still expects F-372 (for the judge).
- Comprehension. The reader could not tell what "the trait table's search by the prelude's names" is. Source, the report's section of that name: the team's search answers a bare name that the component does not declare from `CompilerBuiltin`, `CompilerLibrary`, `CompilerAlgebra` or `GeneratorLibrary`. **Wording**: "The trait table's search of the prelude's four components for a bare name that the component does not declare stays until the prelude goes, ...". "the special arrow of a functional method" (this entry alone), source item 2 of "What changed and why": "the arrow of a functional method that `OverloadingOracle.lteq` compares". "the trait table" is in `concepts.md`.
- **Concept**: a worker's choice.

### F-392
Pass. R-1093's notes hold `CodeGen.typeVariableMethodOwner`'s half.

### F-393
- Coverage: claims 3 and 4 (the scratch-copy run, ASM's verifier) are removed against the map's "stays". The decision looked for, whether a program against the one library runs with the verifier on and which library methods fail it, is F-396's ("runs with the JVM's verifier on, as `Hello` does") and R-1054's notes (`RangeInternals`, `FullRange2D` and `FullRange3D`); no live file cites F-393 (only finished climb-batch-34 records). The removal passes the test.
- Comprehension. "(R-983)" stands bare after "This holds also where the later closure uses the same name, ... as a numeral's coercion parameter `r`", which reads as a fixed defect; R-983 is `NEGATIVE-BOUNDED` and open (a task still captures `n`, `r`, `v`, passed and never read; its `VerifyError` half was repaired in `forLocalVarDecl`). **Wording**: "... as a numeral's coercion parameter `r`, which a task still captures and never reads (R-983)".

### F-394
- Fidelity: "so the count and the distance stay 0" became "so they add nothing to the distance (F-53)"; the checker count is dropped. **Wording**: "to the distance or the checker count (F-53)".
- Comprehension: "(P-146, P-157)" gave the reader no words. **Wording**: "(P-146, which keeps a self-typed trait's signatures at the plain trait type; P-157)" (P-146's opening and body).

### F-409
- Fidelity: the before (25 twice) goes to the history; "The rung's measure found no method twice in the one library's 2,208 classes" is the report's `dupscan` after. Pass.
- R-?2: see Rows (wording). **Concept**: "descriptor" in its two senses (see Concepts).

### F-362 and its new entry
- The kept line: pass. Line numbers cut; "two of the model's sums" for "lines 23 and 47".
- The new entry, "The build after an edit of a parser grammar regenerates the two tracked parsers, ..., and the edit's commit holds them": **rule**, three ways.
  - The opening holds two claims joined by "and".
  - "the edit's commit holds them" is a worker's choice stated as a property: `rung-parser-declarations/REPORT.md`, "Decisions" 5, "The generated parsers are committed. Way not taken: leaving them to the gather, which leaves the branch with grammars newer than its parsers; the build decides by file dates, so a fresh checkout would run the base's parser." The resort rule asks to mark it.
  - By the test of "What stays": the skill's `references/toolchain.md`, "Generated sources", already says "These generated sources are committed: ... The parser grammars generate the parsers." A worker with the skill loaded commits them anyway, so the entry changes no decision, except by naming the two files and the reason. Either remove it (no live file cites F-362 for it, `splits/F-362/repoint.md`), or keep a one-claim opening, "After an edit of a parser grammar, the build regenerates the two tracked parsers, `parser/Fortress.java` and `parser/templateparser/TemplateParser.java`.", with the body "A grammar edit's commit holds them, a worker's choice (`compile-ladder/rung-parser-declarations/REPORT.md`, "Decisions" 5): the build regenerates a parser by file dates, so a fresh checkout would run the parser that was committed."
  - `concepts.md`'s "Missing, not false: the skill's building reference names `Fortress.ast`'s generated sources but not the two parsers" is false: `toolchain.md:15` names the grammars' parsers among the committed sources.

### F-363 (with F-387 and F-398's claims 1 and 2)
- Coverage. Claim 5 had a limit: "so a subscript, a parenthesised item or a tight identifier after a dotted method call parses too; of these, one test compiles a subscript, `Maker.f()[5]^2`". The new line keeps the first half and moves the test to the list ("(with `Maker.f()[5]^2`)"), so that the parenthesised item and the tight identifier after a dotted call are untested is lost. `proposals.md` says claim 5 stays. **Coverage**: "...parses too; of these, only a subscript is compiled by a test, `Maker.f()[5]^2`".
- Wording, three points.
  - "So a model line may write `p.wq^T x` and `(onehot(ks, 5))^T dx`, and a program for both paths writes these forms unparenthesised." In F-387 and F-398, "these forms" were the subscript's math items (`x[5]^2`, `g[1][2]`, `x[5]k`). Here the nearest antecedent is `(onehot(ks, 5))^T`, whose parentheses must stay (`f(x)^T` is a static error, as the same entry says). And F-387's source says "may write". The reader asked "must or may?". **Wording**: "..., and a program for both paths may write a subscript and the math items after it without parentheses, as `x[5]^2`, `g[1][2]` and `x[5]k`."
  - The opening's "a parenthesised call" reads as `f(x)` as well as `(f(x))`, and `f(x)^T` is refused. **Wording**: "a call in parentheses, as `(f(x))`".
  - "math items" is in `concepts.md` (syntax area part).
- Moved claims: F-387's 1 to 5 and F-398's 1, 2 and copies of 10 to 12 are present, with `tests/SubscriptThenSuperscriptWalk.fss` and both report pointers. R-1114 verified (`NEGATIVE-VERIFIED`, "a bare `Syntax Error` on both paths"); R-1163 holds the workaround `(a[1]^2)!`.

### F-369 (with F-398's claims 3 to 12)
- Fidelity: the wildcard case is marked as "Decisions" 3 of `rung-tuple-binding/REPORT.md` ("a binding of wildcards only emits nothing ... never evaluated on the compiled path"); R-1011 (the first-read rule's defect) stays with the rule; the walk message is marked with the section "Decisions" of `rung-walk-subscript-tuple-binding/REPORT.md`, whose decision 3 builds the reference to the temporary. `forVarDecl` is `DesugarerVisitor.java:853`. Claim 8 (the model's checker site, F-58) cut as the map says. Pass.
- Comprehension, two old sentences the reader could not read. **Wording**:
  - "The checker gives the tuple that it rebuilds from the checked elements their tuple type" to "... gives the tuple that it rebuilds from the checked elements the tuple type of those elements".
  - "it checks the right side again against each name's type" to "it checks the right side again against the tuple of the names' types, each name's declared type or else its element's". Source: `scala_src/typechecker/impls/Decls.scala`, the comment "Where some of the names declare a type, the RHS is checked again, expecting each name's type", and `checkExpr(rhs, NF.makeTupleType(..., nameTypes), ...)`.
- **Concept**: a worker's choice, twice.

### F-372
- Fidelity: "The batch's planner chose both readings as defaults, and the curator has not decided them" to "Both readings are a worker's choice (... "Decisions" 1 and 3)": the report gives both as the worker's decisions at forks M1 and M2. R-1037's scope ("where the traits have static parameters") is the row's claim. The closed rows R-990, R-732, R-571 are the named tests' reproducers. Pass. `review-queue.md:247` (item 559) still asks the curator about the two-path case, with F-372 as home; F-372 still holds what it needs.
- Comprehension. "Both readings" unnamed; and the reader saw a conflict between "inherits both declarations" and the code generator's writing of one, which `compiler.md` calls unsettled. Source, `rung-method-forwarders/REPORT.md`, "What the specification settles": the text gives the object both declarations; "That case is the decision 'the lower type's declaration' below and the question for the curator." **Wording**: "Both readings, the lower type's declaration and the api's body, are a worker's choice (...). By the traits chapter's text, an object that reaches one method along two paths, one through a trait that declares it again, inherits both declarations, where the code generator writes the lower one by the first reading; the checker refuses that form where the traits have static parameters (R-1037)."
- **Concept**: a worker's choice.

### F-378
Pass. The false "the one library's own arrays run compiled only after the switch-over" is replaced from R-1171 (a pair subscript on an object below `Matrix` dies against the one library; with the verifier on, the library's matrices stop first at R-1054) and R-1054. R-1171's rewrite drops "(F-378)" for words. The reader's two points are mild.

### F-387 (merged into F-363)
All five claims are in F-363. Its claim 3, "a program for both paths may write them unparenthesised", lands as "writes these forms unparenthesised" with a new antecedent: the wording failure under F-363. Live citers `sources.md:1435` and `review-queue.md:991` are in `repoint.md`.

### F-398 (merged into F-369)
Pass. Claims 1 and 2 in F-363; 3 to 12 in F-369; 10 to 12 copied to F-363. No live file cites it.

### F-399
Pass. Line numbers cut for `compiler/OverloadSet.java` (`argumentLocal` at `:2365`).

### F-400
Pass. Claims 4, 6, 7 moved to F-88 with `XXXOverrideNothingCompiled`; R-1230 and R-1106 each name their own wall (both rows "refuses"); "a valid `override`" with the pointer to F-88 narrows the old "may write `override`" toward the source. The reader resolved everything.

### F-406
- Fidelity: "The curator has decided neither" cut; the choices are "8. Decisions" 3 (fork M2's first way) and 4. Claim 7 kept for its receiver, with its corrected evidence: `compiler_tests/ComprisesFunctionalMethodNarrowedReturn` exists and asserts the narrower return, and `rung-checker-most-specific/REPORT.md` item 1 builds it (fork K1). Pass.
- Comprehension, two points. **Wording**:
  - "The desugarer makes `c.t := v` a call with no arrow, the checker's type for a call" to "The desugarer makes `c.t := v` the dotted call `c.t(v)`, which carries no arrow, the type that the checker gives every other call". Source: the report's section 1 ("into the dotted call `c.t(v)` with no arrow"; the team's note, "some method applications ... don't have an OverloadingType").
  - "The written method is a default of the plan" reads as PLAN.md's. The old said "the batch's plan". Write "the batch plan's default (fork M2)".
- **Concept**: fork, and a batch plan's default (see Concepts).

### F-414
Pass. Claim 3 kept for its receiver; the runtime chunk takes it into F-117 (`runtime/proposals.md:194`).

### F-416 and its new `dim` entry
- Kept line: pass on fidelity; claims 7 and 8 kept for receivers in their quoted words. The reader's "conflict with the skill" is the skill's error: `build-and-caches.md:13`, "never deletes it", is false since `RatsUtil.getTempDir`'s shutdown hook (`IOUtil.deleteRecursively`). The harness chunk lists that line for the skill writer; this chunk's `concepts.md` does not. **Concept**: "the front end" (see Concepts).
- New entry: pass. The departure from F-182 holds (F-182's opening is the index builder's refusals on both paths; walk loads `dim Length`), and the harness chunk agrees (`harness/proposals.md:143`).
- For the judge: the harness chunk sends claim 8 to a new entry of its own, not F-100 (`harness/proposals.md:54`); `proposals.md`'s "then F-100" should follow that.

### F-368
- Fidelity: pass. R-?3 holds by reading: `CodeGen.java` has no `ArrayElements` case (no match), `compiler.md:42` lists the construct, and no row holds the compiled case (`grep -i 'array literal'` over the ledger finds R-12, R-49, R-1129, all walk or checker).
- Comprehension. The reader met a conflict: `interpreter.md:34` says a block `var` bound to an array literal "is immutable: 'Cannot assign to immutable t' (ledger R-1024)". The entry is right: R-1024 is `FIXED` (`6fdfb985d`), and `tests/ArrayLiteralLocalVar.fss` asserts the `var` mutable. The skill line is false and missing from `concepts.md` (rule, below). **Concept**: "paste" (R-49's word for an untyped literal never built into an array), for the walk area part.

### F-181
Pass. Claim 6 (walk's `CallerViolation`) is R-701's claim; claim 9 is F-320's; claim 8 kept for its receiver. "through the kind environment (F-384)" is F-384's ("a generic trait's member under a `where`-clause `comprises` ... compile (R-812 ...)"). `key.md:303` cites F-181 with R-867 as evidence; R-867 holds `NoClassDefFoundError`. For the judge: the runtime chunk files claim 8 as a new row there, not in F-34 (`runtime/proposals.md:14`).

## Rows

- R-701: pass (only "F-181." cut).
- R-1171: pass ("(F-378)" to "as a compiled method takes a parameter of a declared tuple type").
- R-1089: **rule**. "Until the switch-over (P-38)" became "The placeholder stays until the switch-over replaces the compiler's prelude with the one library." P-38's substance, that the prelude's text is not repaired by the curator's decision, is lost, and a worker may repair the placeholder. resort.md: "Where the row needs a decision's substance, say it in words, as 'the repair is the curator's' does." Write: "The prelude's text is not repaired, by the curator's decision; the placeholder goes with the prelude at the switch-over."
- R-?1: pass. `basic/trait-parameters.tex` has "Operator Parameters"; 1,078 characters, notes 623. `NEGATIVE-BOUNDED` with reproducer `none` is as R-359's; the probes were never tracked, so the notes give their names and commit.
- R-?2: **wording**. Its claim, "the code generator's class writer may write one method twice into a class where two methods' descriptors differ in a generic template and become equal only at an instance", says that the class writer writes the duplicate. The source says the class writer never sees it: `rung-one-library-run-walls/SKEPTIC.md`, "The failure-mode question", "Two held methods whose descriptors differ in a template and agree only at an instance are still not seen". Write: "a class instantiated from a template that the code generator writes may hold one method twice, where two methods' descriptors differ in the template and become equal only at the instance: the class writer's check by name and descriptor does not see that case". `CONTESTED` with `none` is right for an unobserved case. 819 characters.
- R-?3: pass. `aggregate.tex` has "Array Expressions"; 743 characters.
- No row of the six holds an `F-N` or a `P-N`. Each is within 1,200 characters, its claim within 300 and its notes within 700.

## Splits, repoints and the concepts file

- `splits/F-362`, `splits/F-416`: `kept.md` equals the line in `clean.txt`. Their `repoint.md` are right: nothing outside FACTS cites F-362 for the parsers or F-416 for the `dim`.
- `repoint.md`: right, with one nit (rule): "`key.md:165`: 'Both rows are fixed (F-400)'" is at line 166; line 165 is empty. The other lines were checked at their files (`sources.md:1435`, `:1465`, `:1567`; `review-queue.md:991`, `:995`; `key.md:167`, `:168`, `:170`, `:172`, `:173`), and F-292's pointer (`FACTS.md:137`) is the only FACTS pointer to F-400 for the checker's refusal. F-391's other citers (`PLAN.md:77`, `:79`; `review-queue.md:894`, `:996`) and F-352's (`FACTS.md:172`) mean the trait table and stay.
- `concepts.md`, **rule** (its "For the skill writer" part):
  - missing: `.claude/skills/fortress-repo/references/interpreter.md:34`, "is immutable: 'Cannot assign to immutable t' (ledger R-1024)": false, R-1024 `FIXED`, `tests/ArrayLiteralLocalVar.fss` (F-368);
  - missing (the harness chunk lists it): `references/build-and-caches.md:13`, "never deletes it": false, `RatsUtil.getTempDir`'s shutdown hook (F-416);
  - false: the "Missing, not false" line on the parsers (see F-362).

## Concepts

Concepts that the reader lacked and that `concepts.md` does not list:

- **a worker's choice**: what the mark means for the next worker: a choice landed without the curator's word, which another worker may change under `exploring.md`'s four conditions ("The choices that are yours"), and record.md's line 22. Asked in F-338, F-369, F-372, F-391, F-406. Define in the `fortress-repo` core, beside "The choices that are yours".
- **rung; fork; a batch plan's default**: one unit of work of a climb batch; a choice that the batch's plan names, with a default that a rung takes. Used by F-23, F-409, F-406 (and F-391's source). Define in the short orientation.
- **paste**: walk's untyped array literal, an `IUOTuple` never built into an array (R-49). F-368. Define in the walk area part.
- **the front end**: the parser, its syntax checker and the disambiguator, which both paths run (the `rung-front-end-build` report's files). F-416 and its new entry. Define in the `fortress-repo` core.
- **RTTI; descriptor**: the run-time type object of a generic instance (`RTTI.java`), a static argument's descriptor in it, and apart from it a JVM method descriptor, which F-409 uses. F-39, F-409. Define in the compiled-path area part.
- **`DefaultTraitMethods`**: the class that holds a trait's bodies as static methods. F-325, mild. The compiled-path area part.

Defined in the entry, as wording above: `LinkShell` (F-22), the special arrow (F-391), R-983's coercion parameter (F-393).

## What the text adds

Characters, old and new (`clean.txt`; the old line at `a8e937ab8`). A merged entry's new length is 0; its text is in its taker.

| entry | old | new | sentences added, and the test |
|---|---|---|---|
| F-22 | 1480 | 1045 | none; pointer words "(R-320, the messages and the workaround)": shape |
| F-23 | 524 | 668 | "Evidence: observed by the rung's probe; which productions take in the comment was not traced.": shape, from R-359; a worker who repairs R-359 needs the untraced part |
| F-39 | 1217 | 1238 | "The compiled checker's abstract-method check does not substitute it (F-267).": a limit of the opening; changes a compiled `opr` trait with an abstract operator method |
| F-88 | 594 | 1348 | F-400's claims 4, 6, 7 (moved); "(F-147)": pointer for "as walk does" |
| F-226 | 1224 | 1208 | none |
| F-267 | 544 | 833 | "The check runs on object declarations and object expressions only.": condition, settlement 2; tells a worker that a subtrait is not refused. Evidence sentence: shape |
| F-320 | 1532 | 1408 | none |
| F-325 | 2692 | 2537 | F-391's claims 4, 5 (moved), with two tests |
| F-338 | 585 | 696 | "and it was left in place, a worker's choice (...)": marks a choice (rule); keeps a worker from taking the method for the cause |
| F-391 | 1246 | 1154 | F-352's claim 8 (came in); "what such a call runs, and where it stops, is F-325's": its claim 3 needs the limit (record.md question 5) |
| F-392 | 683 | 707 | none |
| F-393 | 1244 | 587 | none; the history recast as a present condition |
| F-394 | 1489 | 1376 | "(F-53)": the owner of the count |
| F-409 | 1076 | 1084 | "(R-?2)": the new row |
| F-362 | 1338 | 1125 | none (kept line) |
| F-362 new | 0 | 389 | the whole entry: fails the test (the skill's `toolchain.md` holds the decision), see F-362 |
| F-363 | 2182 | 2952 | F-387 and F-398's claims (moved); "A subscript that is a math item of its own ..." states them for both paths |
| F-369 | 2000 | 2898 | F-398's claims (moved); two choice marks; "(its open defect: R-1011)": pointer words |
| F-372 | 1819 | 1747 | "Both readings are a worker's choice (...)": the corrected choice |
| F-378 | 1323 | 1424 | the R-1054 clause and the R-1171 form: the fix of a false claim |
| F-387 | 757 | 0 | merged |
| F-398 | 1774 | 0 | merged |
| F-399 | 1357 | 1315 | none |
| F-400 | 1789 | 1103 | "the checker's refusals of an `override` are F-88's" and "valid": the moved claims' pointer, which its claim 9 needs |
| F-406 | 1842 | 2086 | claim 7's corrected evidence; the decisions' pointer: shape |
| F-414 | 507 | 521 | none |
| F-416 | 1795 | 1679 | none (kept line) |
| F-416 new | 0 | 363 | claims 1 and 2 (moved), with their test and pointer |
| F-368 | 1374 | 1336 | "(R-?3)": the new row |
| F-181 | 1619 | 1457 | "through the kind environment (F-384)": pointer words, from F-384 |
| total | 37606 | 36284 | |

Every added sentence but the new F-362 entry changes a decision or is a part of the shape.

## For the judge

- F-352's claim 8 is in F-391, not the map's F-372; the runtime chunk expects F-372 (`runtime/proposals.md:12`).
- F-181's claim 8: the runtime chunk files it as a new row (`runtime/proposals.md:14`), not in F-34.
- F-416's claim 8: the harness chunk makes a new entry for it (`harness/proposals.md:54`), not F-100. Its claims 1 and 2: the harness chunk agrees that F-182 takes nothing (`harness/proposals.md:143`).
- F-416's claim 7: the overloading chunk takes it into F-419 with a widened opening (`overloading/proposals.md:20`). F-406's claim 7: the comprises chunk takes it (`comprises/proposals.md:82`). F-414's claim 3: the runtime chunk, into F-117 (`runtime/proposals.md:194`).
