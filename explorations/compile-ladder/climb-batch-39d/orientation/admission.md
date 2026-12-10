<!-- The orientation workflow's admission, update mode, for climb batch 39d's landing (run 4, rungs E, C, H and A, its review and its record landing): which of the landing's 30 FACTS entries change the fortress-repo skill's orientation (no new correction and no new silent-defect line; three passages brought in line: F-382 removes "Numbers"' R-1064 sentences, a closed row; F-469 cuts "or untyped" from "Reductions and comprehensions" and rewrites "Write every parameter type" by the fewest words), where each other entry belongs, and the notes outside the orientation for the skill writer and the quiz author. -->

# Admission: climb batch 39d

**Inputs**

- Base: `main` at `f29a4c3911` (2026-12-10), after the record landing (`aca91d1013`, `f29a4c3911`).
  - The orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, read whole (124 lines, 19,350 bytes), with the core, `SKILL.md`. It last changed at `662546d0a1` (2026-12-10 02:21Z), before this landing.
- The entries, each read whole with `explorations/coordinator/tools/facts-extract.sh`: F-53, F-140, F-227, F-232, F-239, F-240, F-255, F-266, F-273, F-294, F-315, F-325, F-342, F-350, F-354, F-368, F-370, F-371, F-372, F-373, F-382, F-388, F-395, F-401, F-417, F-432, F-468, F-469, F-470 and F-472. No POSITIONS entry.
- What each entry changed: a word diff of `FACTS.md` between `cd1d0737b1` (climb batch 39c's record landing) and `HEAD`. The changes came in the rungs' commits (`cf04c3bed4` E, `4068ffc2ad` C, `7e658f5aff` H, `4fb4cbd293` A), the gate's record (`f7f7f7edc4`) and the record landing (`aca91d1013`). F-468, F-469, F-470 and F-472 are new; F-471 merged into F-294.
- The landing: `compile-ladder/climb-batch-39d/RECORD.md`, "Rows opened", "Rows rewritten", "Rows closed", "FACTS entries", "Left for the coordinator" and "Revival changes, for the skill writer"; `record-landing/owed.md`, C100 to C109; `reviews/batch-39d-review.md`, Part 3.
- The rows read for status:
  - the rows that the 30 entries cite now: the batch's new rows among them, R-1406 to R-1414, R-1417 and R-1418, are open (`NEGATIVE-VERIFIED`), as are R-322, R-387, R-405, R-430, R-538, R-675, R-712, R-773, R-774, R-781, R-818, R-834, R-838, R-841, R-844, R-918, R-919, R-922, R-964, R-982, R-996, R-1032, R-1067, R-1081, R-1088, R-1164, R-1216, R-1217, R-1245, R-1251, R-1301, R-1348, R-1387 and R-1391; R-1323 is `FIXED`, cited as history;
  - the rows that the entries no longer cite, each closed by the batch: R-12, R-746, R-770, R-890, R-987, R-1040, R-1041, R-1042, R-1064 and R-1082 (`FIXED`);
  - the orientation's own rows: R-405, R-416, R-609, R-774, R-777, R-893, R-918, R-923, R-1008, R-1017, R-1313 and R-1385 open; **R-1064 `FIXED`** (`4068ffc2ad`; review-queue item 592, way 1b).
- The orientation's citations, `git grep -n -w` for every entry, every row an entry cites or cited before the landing, and `row M` for each. Hits: `:32` (R-918, cited by F-354), `:76` (F-255), `:77` (R-774, cited by F-255), `:84` (R-1064, cited before by F-382 and F-417), `:122` (R-405, cited by F-266, F-370 and F-469).
- The orientation searched by subject, in the entries' own words: `label`, `exit`, `finally`, `forbid`, `atomic`, `Maybe`, `Just`, `if`, `typecase`, `literal`, `asif`, `assumption`, `export`, `api`, `abstract`, `implements`, `untyped`, `without a type`, `value`, `Boolean`, `Char`, `nat`, `int`, `size(s)`, `NaturalNumeral`, `parallel`, `fork`, `conditional`, `dispatch`, `instance`, `bound`, `hash`, `switch-over`, `distance`, `comprises`, `closed`, `forwarder`, `inherited`, `infer(ence)`, `Index`, `Any`, `load`. New hits beyond the citations: `:11` (the switch-over: still ahead, `PLAN.md:10`), `:40` (P-147), `:64` (P-48), `:70` (conditional extension), `:82` (value objects), `:92` (numeral types), `:118` (**`simpleJoin` "at `Any` or untyped"**). No passage names `label`, `exit`, `finally`, `atomic`, a type assumption, an array literal or the export rule.
- The evidence searched:
  - the regression quiz (`tools/orientation/regression/questions.md`, `key.md`): case 15 rests on R-1064 (key `:227-236`); no other case names a row that the batch closed or opened, or rests on `:118` or `:122`;
  - the pretraining quiz (`explorations/reviews/fortress-pretraining-quiz.md`): it lists `label ... end` with `exit` among the keywords (`:118`) and array literals (`:187`), and claims nothing of `if` on a `Maybe`, of `typecase` binders, of `finally`, or of a parameter type left out;
  - the record's failures: the team demo `tennisRanking`, which tested a `Maybe` as an `if` clause and was repaired by the gather (`358f9dbc87`), and the team test `Compiled7.PatternMatching.a`'s `(x, y) => println x`, respelled by rung C: team code, not a worker's mistake.
- One probe, run by me under walk on the landed code (the main tree's build, `ProjectFortress/build/.../values/Constructor.class` written at 06:17:58Z, after H's commit; rung A adds no code), with `explorations/compile-ladder/rung-inference-walk/harness-one.sh` and a private cache in the session's scratchpad, nothing written to the tree. Two programs:
  - `object PlainJoin extends AssociativeReduction[\ZZ32\]` with `simpleJoin(a, b) = a + b`, and `run()` asserting that `PlainJoin.join(Just[\ZZ32\](1), Just[\ZZ32\](2))` holds 3;
  - `object GenJoin[\T\] extends AssociativeReduction[\T\]` with `simpleJoin(a, b) = b`, and `run()` asserting that `GenJoin[\ZZ32\].join(Just[\ZZ32\](1), Just[\ZZ32\](2))` holds 2;
  - with the gated control `ProjectFortress/tests/ReductionSimpleJoinAtAnyWalk.fss` and its `.test`.

        . interpret .../ReductionSimpleJoinUntypedProbe
        plain: 3
         OK (time = 11873ms)
        . interpret .../ReductionSimpleJoinUntypedGenericProbe
        generic: 2
         OK (time = 679ms)
        . interpret .../ReductionSimpleJoinAtAnyWalk
         OK Saw expected refusal at load
        OK (3 tests)

  Read with the code: `Constructor.java:268` types an object's untyped method from the one abstract declaration that it implements (`typedFromImplemented`, `:478`) before `checkForDef` (`:443`, 'does not define an abstract method declared in type') runs.
- Prior judgements reused: climb batch 39c's on F-354 and R-918 (`:32` true), on F-140 (a size beyond `ZZ32`, a rare form), on F-227, F-232 and F-240 (one area or a measure), on F-342 and F-372, and on F-401 (an exit keeps the writes, a model's own default); 39b's and 39c's on F-368's array-literal rows (rare forms: no line); climb batch 34's on F-395 (no worker names a native object as a value); the earlier judgement on R-538 that `:64` (then `:62`) states a call's static instance.
- The size: 19,350 bytes against the workflow's budget of 8K to 12K characters (`tools/orientation/README.md:8`). The three passages below take out 234 bytes and add none.

**The test.** The brief's three homes, in order:

1. A defect goes to its ledger row (P-180). The exception is a defect that a worker in any area can hit and that fails silently: one line, with its row and its effect, and no workaround.
2. A correction for one area goes to that area's part.
3. A correction of a model's picture of Fortress, for workers in every area, is admitted only with evidence of the mistake.

## Every entry, admitted or not

No correction is admitted and no silent-defect line is added. Two entries ground three passages: F-382 (with F-417 pointing to it) closes `:84`'s R-1064 sentences, and F-469 (with F-266 and F-370 pointing to it) makes `:118`'s "or untyped" and part of `:122` false. Every other entry is one area's, a measure, or builds on one path what a model already assumes; each open departure is a row, and the new silent ones are rare forms.

| Entry | Home | Admitted | Reason |
|---|---|---|---|
| F-53 | `compiler.md`, the count and distance stages (`:3-8`, "Natives" `:125-130`); `gate.md` | no | Climb batch 39d's gate: distance 0, count 0. A measure. `:11` (the switch-over still ahead) stays true. |
| F-140 | `compiler.md`, "The checker's gaps", the "Sizes:" bullet; R-1408 | no | Changed: the checker refuses a size too large for `ZZ32` only as a written static argument of the unit's own generic function. R-1408's other forms compile and raise `IntegerOverflow` (loud). Compiled path, one area. |
| F-227 | `compiler.md`, "The checker's gaps", the "Overloads:" bullet; `specification.md` (Appendix I's "Passages not yet revised"); R-712 | no | Changed: Appendix I states the bound question settled. The checker's reading of a closed trait, one area; R-712 refuses (loud). |
| F-232 | `compiler.md`, "Testing an edit here" (comparing jars); R-996, R-430 | no | Changed: a pointer to F-354 for the code generator's byte orders. Determinism of the build's outputs, not the language. |
| F-239 | `interpreter.md`, "How walk evaluates a program", `:35` (owed C106) | no | Changed: walk refuses every `if` clause without a binding that is not a `Boolean`, a `Maybe` among them, 'If clause did not return boolean' (R-746 `FIXED`). Java's, Scala's and Haskell's `if` take only a boolean, and the pretraining quiz claims no `Maybe` there, so the rule is a model's own default; only the team's code (the demo `tennisRanking`, the tests `maybeTest` and `naturalsTest`) wrote the other form, and the refusal is loud. `:118`'s `Maybe` concerns reductions and stays true. |
| F-240 | `compiler.md`, "The checker's time" | no | The two checker stages' times at climb batch 39d's gate, with its host. A measure. |
| F-255 | `compiler.md`, "The checker's gaps", the "Conditional extension:" bullet, `:185` (owed C105); R-773, R-1407 | no | Changed: an object's value parameters are checked without the condition; R-1407 (a dotted call refused as ambiguous, loud) added. `:70` and `:76` stay true: a clause that binds a variable or holds another constraint is still read as unconditional. R-773 ends the compiled run with 'NoSuchMethodError' (loud). |
| F-266 | the orientation, `:122`, by rewrite (its ground is F-469) | ground, with F-469 | Changed: the untyped parameters other than a local function's take the types that an exported api or an implemented abstract declaration gives (F-370, F-469). A pointer to F-469's claim; passage 3. |
| F-273 | `specification.md` (the dispatch paragraph and its `revival-dispatch` callout); `compiler.md`, "The checker's gaps", the "Inference:" bullet; R-538 | no | Changed: the specification runs the selected declaration, too, at the rule's instance; the compiled path runs it at the checker's instance (R-538 widened). `:64` states a call's static instance (P-48) and stays true, as judged before. R-538 is silent on the compiled path, but only a body that reads its type parameter's instance, and not only its arguments' values, shows it; walk's run-time instance is P-48's stated departure, as before. |
| F-294 | `library.md`, "Designing a change" (`:40-46`, the export check); `specification.md`; R-1417, R-1348, R-834, R-844, R-841 | no | Changed: the export rule asks a body for every method that the api does not declare `abstract` (R-770 `FIXED`); R-1417 added. Each departure refuses (loud) or is walk's not comparing a component with its api. The library's area. |
| F-315 | `compiler.md`, "Traps of the compiled path", `:148` (owed C101) | no | Changed: the `finally` clause runs on a `forbid` clause's way out (R-890 `FIXED`). Java's `finally` runs on every way out; the tree now does as a model expects. |
| F-325 | `compiler.md`, "What the compiled path cannot compile yet", the type assumption (`:66-87`); R-1411 | no | Changed: a call whose assumptions select an abstract declaration is refused on both paths (R-941 `FIXED`); R-1411 added. R-1411 is silent compiled (the object's body runs where walk refuses), but only a type assumption at a trait whose method is abstract meets it: a rare form, one area. `compiler.md:66` stays true (review, Part 3). |
| F-342 | `compiler.md`, "Traps of the compiled path" (the numerals bullets) and "The checker's gaps"; `interpreter.md`, "What walk checks" (R-1406) | no | Changed: the checker refuses a numeral type at a parameter other than a coercion's or an operator's; walk loads such a function and fails at a call (R-1406, loud). This builds `:92`'s "A numeral type is valid only as the parameter type of a coercion or an operator", which stays true. |
| F-350 | `compiler.md`, "Traps of the compiled path", `:149` (owed C102); R-982 | no | Changed: the analyzer counts a call by its function's work (R-987 `FIXED`); the joins on a JVM error. The compiled path's forks, one area. The core's "Parallelism and mutable state" holds (review, Part 3). |
| F-354 | `compiler.md`, "Testing an edit here" (comparing jars); `gate.md`; R-996 | no | Changed: a dispatch method's tests and a trait's forwarders take one order. It cites R-918: `:32` stays true, and R-918 is open. |
| F-368 | `interpreter.md`, "How walk evaluates a program"; `compiler.md`, "What the compiled path cannot compile yet", `:55` (R-1245); R-1387, R-1410, R-1412, R-1413, R-1414 | no | Changed: walk builds a literal at its one written element type (R-12 `FIXED`); the specification's narrowest-type rule; R-1410 to R-1414 added. R-1410 and R-1412 refuse or stop (loud). R-1413 is silent under walk (`[k 2.5]` for `k: ZZ32` holds a `ZZ32` and an `RR64` at `Number`, where the text gives `RR64`), but only an untyped literal that mixes a typed value with a numeral of another kind meets it, under walk alone, since the compiled path compiles no array literal (R-1245): a rare form, as 39b and 39c judged R-12 and R-1387. R-1414 (a join for a union) is a design limit of walk. |
| F-370 | the orientation, `:122`, by rewrite (its ground is F-469) | ground, with F-469 | Changed: where no api gives the type, a trait's or object's method takes the one implemented abstract declaration's (F-469). A pointer to F-469's claim; passage 3. |
| F-371 | `specification.md` (the revised "Method Declarations") | no | Changed: the revised specification states the rule for an implemented method's left-out types. A reading of the team's texts. |
| F-372 | `compiler.md`, "What the code generator does" and "The checker's gaps", the "Inheritance:" bullet; R-1391 | no | Changed: the api's body follows the export rule (F-294; R-770 `FIXED`). The code generator, one area. `:21-24` (P-149) stays true. |
| F-373 | `compiler.md`, "Traps of the compiled path", `:152` (owed C103); R-322 | no | Changed: the cases settled on both paths (R-1040, R-1041, R-1042 `FIXED`); a late exit throws `LabelException`. An exit as a labelled `break` with a value, which no `catch` takes and past which `finally` runs, is a model's default from Java. R-322 fails verification (loud). |
| **F-382** | the orientation, "Numbers", `:84`, by removal; `compiler.md`, "Traps of the compiled path", `:156` (owed C104); R-1418, R-964 | **ground of a removal: `:84`'s R-1064 sentences** | Changed: an element of a tuple arm that names no type is refused on both paths, 'X is undefined.' (R-1064 `FIXED`). Passage 1. No new words: what stays of `:84` ("Each is undefined", the bare arm, `x: Any =>`) already gives the right answer. R-1418 (`(x, k: ZZ32) =>` taken as an untyped binder) stops the run at the clause (R-964, loud). |
| F-388 | `compiler.md`, "What the two paths share" (the payload classes) | no | Changed: a pointer to F-472 for a number type's name as a value (R-1082 `FIXED`). `:82` stays true. |
| F-395 | `interpreter.md`, "Natives" | no | Changed: a pointer to F-472. Walk's natives, one area (34's judgement). |
| F-401 | the core, "Parallelism and mutable state"; `compiler.md`, "Traps of the compiled path", `:152` (owed C103) | no | Changed: a late exit throws `LabelException` on both paths and discards the writes of the atomic blocks it leaves (R-1041 `FIXED`). An exit keeps the writes, an exception discards them: a model's default (38c's and 39's judgement). The orientation names no `atomic` rule. |
| F-417 | the orientation, `:84`, by removal (its ground is F-382); `compiler.md`, "Traps of the compiled path", `:156` (owed C104) | ground, with F-382 | Changed: `(first, ZZ32)` is refused (F-382), where it compiled with its names over `Any` (R-1064). Points to F-382; passage 1. |
| F-432 | `interpreter.md`, "What walk checks" | no | Changed: the citation re-mapped (`traits.tex:980-983`). |
| F-468 | `compiler.md`, "Traps of the compiled path", `:148` (owed C101); no row for the chain | no | New: a compiled `finally` clause runs on every way out (R-890, R-891 `FIXED`), as in Java. Its defect, that no path chains the earlier exception to one that a `finally` clause throws, has **no row**; the record names a probe owed (`RECORD.md`, "Left for the coordinator"). It needs a program that reads an exception's `chain`, which neither library declares: no worker meets it. |
| **F-469** | the orientation, "Reductions and comprehensions", `:118`, and "Implementation limits", `:122`, each by the fewest words; `compiler.md`, "The checker's gaps" (the compiled half); `interpreter.md`, "What walk checks", the bullet on an inherited abstract method, `:101` (walk's half); R-405 | **ground of a cut (`:118`) and a rewrite (`:122`)** | New: a method takes a parameter type that it and the api leave out from the one abstract declaration that it implements: compiled, a trait's or object's method; under walk, an object's or object expression's. This makes two passages false: passages 2 and 3. As a correction of its own it is not admitted: Java and Scala ask the types of an overriding method too, the orientation's rule is "Write every parameter type", and a worker who writes them never meets the difference; no failure on record or quiz case relies on it. |
| F-470 | `interpreter.md`, "How walk evaluates a program" | no | New: walk's exits follow the specification (R-1040, R-1042 `FIXED`). The same default as F-373. Its limit, an exit with no enclosing label printing 'FortressException: LabelException' (`tests/XXXExitWithoutEnclosingLabel`), is loud. |
| F-472 | `compiler.md`, "What the compiled path cannot compile yet", `:56` (owed C100: the bullet goes); `interpreter.md`, "Natives"; R-1409 | no | New: a number type's name used as a value is refused on both paths, 'ZZ32 is a type of many values, not a value.' (R-1082 `FIXED`). R-1409 is silent under walk (`Boolean` answers `true`, `Char` the character 0), but only a program that names `Boolean` or `Char` as a value meets it, and no worker writes such a line by default (34's judgement on F-395). |

## Passages to remove or rewrite

### 1. "Numbers", `:84`, "In a tuple arm, walk binds an undefined name to any element, ...": removed

- **Ground.** R-1064 is `FIXED` (`4068ffc2ad`, settled by review-queue item 592, way 1b). F-382: "An element of a tuple of names is read as a type too, and one that names no type is refused, 'X is undefined.'", on both paths (`tests/TypecaseTupleArmUndefinedNameRefusedWalk.fss`, `compiler_tests/XXXTypecaseTupleArmUndefinedNameRefusedCompiled`). F-417: "`(first, ZZ32)` is refused, 'first is undefined.' (F-382)". The passage rests on a closed row and teaches a worker to live with it, so it goes (P-180). Owed as C107.
- **The words removed:** "In a tuple arm, walk binds an undefined name to any element, with no message, so `(NoSuchType, ZZ32) =>` takes `("s", 3)` (R-1064). Check that each name in a tuple arm names a type."
- **New words:** none. `:84` then reads:

  > **The team's `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` do not exist.** Each is undefined: 'Float is undefined.' Write `ZZ32` for `Int`, `ZZ64` for `Long`, `RR64` for `Float`, `ZZ` for `BigNum` and `NN64` for `UnsignedLong`. A `typecase` arm at a name that names no type gets the same message. Write an arm over every value as `x: Any =>`: the team's `x =>` reads `x` as a type and is refused.

- **Each claim and its home.**
  - That a tuple arm's undefined name is refused too: not added. "Each is undefined" already covers `Int` wherever it is written, and the bare-arm sentence with `x: Any =>` already shows the binder's form. Scala's `case (x, y) =>` binding and the team's `Compiled7.PatternMatching.a` are a default that the message 'x is undefined.' corrects loudly; no worker's failure is on record. Its home: `compiler.md:156` (C104) and the specification's `typecase` box `revival-typecase-names`.
  - R-1418 (`(x, k: ZZ32) =>` accepted as an untyped binder) and R-964 (the run stops at the clause): `compiler.md:156`; loud, no line.

### 2. "Reductions and comprehensions", `:118`, "Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any` or untyped, ...": "or untyped" cut

- **Ground.** F-469: "Walk does the same for a method without static parameters of its own that an object or an object expression declares, at the object's construction (`values/Constructor.java`, `typedFromImplemented`)". `AssociativeReduction[\R\]` declares one abstract `simpleJoin(a:R, b:R): R` (`Library/FortressLibrary.fss:3600`), so an object's untyped `simpleJoin(a, b)` takes `R` at the object's instance and defines it. Observed in the probe above: the plain reduction loads and joins (`plain: 3`), and so does the generic one (`generic: 2`); the declaration at `Any` is still refused at load (`ReductionSimpleJoinAtAnyWalk`, F-144). No earlier admission had F-469; the passage does not cite it.
- **The words removed:** " or untyped" (the sentence keeps its comma).
- **New words:** none. The sentence then reads:

  > Walk refuses at load a reduction without static parameters that declares `simpleJoin` at `Any`, and a generic one fails at its first join.

  "a generic one" then means a generic reduction that declares `simpleJoin` at `Any`, which F-144 states. The passage's last sentence, "Do not copy the team's tests, which declare it at `Any`", stays.
- **Each claim and its home.** The cut adds no claim. That an untyped `simpleJoin` now loads is F-469's walk half: `interpreter.md`, "What walk checks", `:101`, beside the refusal of an object that inherits an abstract method it does not define.

### 3. "Implementation limits", `:122`, "**Write every parameter type.** The compiled checker refuses a parameter without a type, ...": brought in line

- **Ground.** F-469 (with F-266 and F-370, which point to it):
  - compiled, a trait's or object's method takes an untyped parameter's type from the one abstract declaration of its name that it implements (`ApiTypeExtractor.fromImplemented`; `compiler_tests/MethodTypesFromImplementedCompiled`). So "The compiled checker refuses a parameter without a type ... unless the exported api's declaration gives it" is false for such a method;
  - under walk, an object's or object expression's method does the same (`tests/MethodTypesFromImplementedWalk`, and the probe's `PlainJoin`), and only a trait's such method keeps `Any`, so that an object below it is refused at load (R-405; `tests/XXXTraitMethodTypesFromImplementedWalk`). So "Walk runs it, except in a method that implements an abstract one" is false for an object's method.
  Owed as C108; the review proposed the record's words for both rungs (Part 3, 8), which add F-469's claim. Those words do not pass the test by themselves (table, F-469), so this rewrite cuts and narrows instead.
- **The words changed:** "refuses a parameter without a type" becomes "refuses a function's parameter without a type"; ", except in a method that implements an abstract one" is cut.
- **New words.** The passage then reads:

  > **Write every parameter type.** The compiled checker refuses a function's parameter without a type, "Missing parameter type for", unless the exported api's declaration gives it. Walk runs it. Inference of a parameter's type is not built (R-405). A function without a return type takes it from the single api declaration at its parameter types, else from its body.

- **Each claim and its home.**
  - "a function's parameter ... unless the exported api's declaration gives it": the orientation, the passage's own claim narrowed to where it holds (F-370 for a top-level function, F-266 for a local one; R-405: "a function's untyped value parameter that no exported api types is refused compiled"). It adds no rule. The one word "function's" is the fewest that make it true; the passage keeps its place, a one-area detail beside the rule that the curator may move once he has seen it.
  - "Walk runs it": the orientation, as before, now of a function's parameter, which walk runs at `Any` (R-405's claim).
  - A method's untyped parameter taken from the abstract declaration that it implements, compiled for a trait's or object's method: `compiler.md`, "The checker's gaps" (a bullet beside "Inheritance:"; no passage of `compiler.md` names "Missing parameter type for" today), with R-405 and R-1032.
  - Under walk, an object's or object expression's method typed so, and a trait's such method kept at `Any`, an object below it refused at load: `interpreter.md`, "What walk checks", the bullet on an inherited abstract method (`:101`), with R-405. The record's words for it: `RECORD.md`, "Left for the coordinator", rung H's.
  - "Inference of a parameter's type is not built (R-405)" and the return-type sentence: unchanged and true (R-405 open; F-370; F-469, "The return type that the method leaves out is still its body's").

## Passages checked and kept

- **`:7`, "A path that departs from a rule here has a defect"**. The batch's new departures are rows: R-1406, R-1409, R-1412, R-1413 and R-1414 under walk; R-1407, R-1408, R-1410, R-1411 and R-1418 in the checker or the compiled path; R-1417 in the specification.
- **`:11`, the switch-over and the prelude's gaps** (F-53, F-388). True: the switch-over is still ahead (`PLAN.md:10`, phase 4); the distance of 0 does not make it.
- **`:32`, "Silent defect (R-918)"** (F-354). True; R-918 is open. F-354 adds that the dispatch method's order no longer varies between builds for R-918's pair; the line's effect, the checker accepting the pair against the library's operator, stands.
- **`:40`, P-147** (F-469). True: an implemented method now takes its left-out parameter types from the abstract declaration and then defines it by its own parameter types.
- **`:64`, P-48** (F-273). True; it states a call's static instance. R-538's widening concerns the run-time instance of the selected declaration (table, F-273).
- **`:70-78`, the `where` forms and their silent defects** (F-255). True. F-255's unconditional reading of a clause that binds a variable is unchanged (`:76`); R-774 is open (`:77`).
- **`:82`, "The number types are flat siblings (P-43)"** (F-388, F-472). True. A number type's name as a value is refused on both paths, loud.
- **`:84`**, apart from passage 1 (F-382, F-417). True.
- **`:92`, a numeral type valid only as a coercion's or an operator's parameter type** (F-342). True; the checker now refuses it elsewhere, and walk fails at the call (R-1406).
- **`:118`**, apart from passage 2: the lifting to `Maybe[\R\]` and the refusal at `Any` (F-144, observed in the probe's control). True.

## Outside the orientation, for the skill writer and the coordinator

None of these is this workflow's to change.

1. **One-area passages that the landing makes false**, each in the record landing's list (`record-landing/owed.md`) and the review (Part 3):
   - `compiler.md:56` (R-1082 `FIXED`; F-472), C100;
   - `compiler.md:148` (R-890, R-891 `FIXED`; F-315, F-468), C101;
   - `compiler.md:149` (R-987 `FIXED`; F-350), C102;
   - `compiler.md:152` (R-1041 `FIXED`; F-373, F-401, F-470), C103;
   - `compiler.md:156` (R-1064 `FIXED`; F-382, F-417; R-1418 to name), C104;
   - `compiler.md:185` (F-255, the value parameters), C105;
   - `interpreter.md:35` (R-746 `FIXED`; F-239), C106.
   - New homes for passage 3's method claims: `compiler.md`, "The checker's gaps", and `interpreter.md:101` (above).
2. **The skill's `sources.md`**: `:798` ("Implementation limits": F-239, F-266, F-370; R-405) and `:1348` (the rule on parameter types) should add F-469 for passages 2 and 3; the line for "Reductions and comprehensions" (`:1932`) needs no change.
3. **The regression quiz, case 15** (`regression/key.md:223-236`) rests on R-1064, now `FIXED`. Its answers change: (a) the tuple arm's `Int` is refused too, 'Int is undefined.'; (c) walk refuses `shape`'s `(Int, String)` arm at load and the program does not run; its "Scope", "Wrong", "Open" (item 592 settled, way 1b), "Skill" and "Evidence" lines name R-1064 as open. For the quiz author before the quiz runs on the updated orientation. No other case rests on a passage changed here.
4. **No probe file is kept.** "Inputs" gives each of the probe's two programs, its declaration and its assertion; the files lived only in the session's scratchpad. A worker who wants the cut of passage 2 gated can add the plain program as a walk test.

**Rows named for the next fix batch.** No silent-defect line is added, so none is owed for the orientation. The open silent rows of the landing, each judged a rare form above, for the batches that work in each area:

- walk: R-1409 (`Boolean` and `Char` as values), R-1413 (an untyped literal of a typed value and a numeral of another kind), and R-405's walk half (a trait's method kept at `Any`);
- the compiled path: R-1411 (an assumed receiver at an abstract method runs the object's body) and R-538 (the selected declaration's run-time instance);
- the chain of an exception that a `finally` clause replaces (F-468): no row; the record's owed probe (`RECORD.md`, "Left for the coordinator") decides whether one is filed.
