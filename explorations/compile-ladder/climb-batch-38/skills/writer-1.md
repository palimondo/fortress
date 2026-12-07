I updated three parts of the `fortress-repo` skill so they match climb batch 38's landing. All of it is one commit, `07d09044f`, which is not pushed. The lint found nothing in the four changed files.

## What changed and why

**`interpreter.md`, "What walk checks"**
- **Was wrong:** it said walk never checks two functional methods of a generic trait or object when it loads them, and so stops a valid pair at run time (ledger R-780). The batch fixed R-780 (`b4361557d`), so walk now checks such a pair on its declared types (F-435).
- **Now says:** "It checks a generic object's methods only when the run first makes an instance of the object, and a generic trait's only in an object of the trait that the run makes. So where the run makes none, an invalid pair loads, as `which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round` in `Holds[\S\]`, which the Return Type Rule refuses (ledger R-1269)."
- **Grounded in:** R-1269, F-435, F-26 and the changed P-45.

**`tests-writing.md`, "Where a test goes, and how it passes"**
- **Was wrong:** it counted only errors from phases after the parse as a refusal at load. Since R-1160's fix (`c199610c6`), the walk test harness also counts the parse's own refusals.
- **Now says:** "…or a static error of the parse or of a later phase before the run, such as the disambiguator's, counts as a refusal."
- **Grounded in:** F-383 and R-1160.

**`compiler.md`, "The checker's time"**
- **Was wrong:** it said the checker always stops at the first stage that finds errors. Since the review's repair (`1a997bf88`) there is one exception. I checked it in `StaticChecker.java:253-298` and `Functionals.scala:1285-1292`. The exception applies only to a component, not to an api.
- **Now adds:** "…with one exception. In a component, where each error of the type check is an 'Ambiguous call' among the component's own declarations, and no stage before it found one, the overloading check still runs. If it refuses the set of declarations, its refusal is reported in place of those errors."
- **Grounded in:** F-42 and F-408.

**`compiler.md`, "What the compiled path cannot compile yet"**
- **Was missing:** the code generator refuses a coercion marked `widens`. I checked this in `CodeGen.java:3558-3561` and `:3633`.
- **New bullet:** "a coercion with the modifier `widens`: 'Don't know how to compile this kind of FnDecl.' (ledger R-1255). Assert its front end with a `typecheck` test, as `parser_tests/WideningCoercionModifier.test` does."
- **Grounded in:** F-437 and R-1255.

**`compiler.md`, "The checker's gaps", the "Imports" bullet**
- **Was missing:** two cases that the checker refuses with the same message.
- **Added:** "The check gives the same message for two declarations of one signature that two on-demand imports bring, and for a component's own `opr`, function or `assert` at a library declaration's exact parameter types. Give such a declaration of your own another name."
- **Grounded in:** F-429 and its two `XXX…` compiled tests.

**`sources.md`**
- It grew by 10 lines: a new dated section, "Climb batch 38's landing, 2026-12-07", with one line for each change above.

## Installed and held sections
- The orientation's admission let no entry in, so its judge did not run. Nothing was installed, and `revival-changes.md` is unchanged.

## Lines that were already true or that I could not place
- **`sources.md:1660` and `:1670`:** these say R-1136 is a tie kept by place, and that row has since closed. They are dated history and still true as history, so I left them.
- **Already true:** the "So the count misses the errors of the later stages" sentence after the edited checker paragraph.
- **The changed P-45 decision:** no other part rests on its old words.

## Choices the record left me, and decisions not taken
- **The bullet for R-780:** I rewrote it to state R-1269, as the landing's list asks.
  - The admission says instead that the bullet should go entirely.
  - Another option is to add R-1268, R-1270 and R-1271 as well. I did not, because the task says to add no sentence for a row that has none.
- **The workaround in the Imports bullet:** "Give such a declaration of your own another name" comes from F-429. It is not a workaround for a defect, because the refusal is correct under the No Duplicates Rule.
- **The `worktrees.md:66` paragraph (running the old code's tests):** I left it unchanged. It still tells workers to run interpreter tests on the old code through the base build's `harness-one.sh`. The landing changed no code here, and the change is about how agents work. The options are:
  - make `old-fortress.sh` the only way to run the old code;
  - add a permission rule that allows the base build's harness.

## For the coordinator
- **Rows that no part of the skill states:**
  - R-1268, R-1270, R-1271 and R-1272 (walk's checks of generic dotted methods);
  - R-1277, R-1273, R-1283 and R-1233 (the checker's gaps);
  - R-1278, R-1279 and R-1280 (the run walls under the one library).
- **The R-780 clause in P-45:** its new words agree with the new bullet.
- **Possible workarounds for open defects** (the admission flags these):
  - `compiler.md:186` tells the reader to leave the name out of the whole import (R-813);
  - `compiler.md:58` tells the reader to write no such `println` (R-1098).
- **Workflow and brief fixes from the landing's list:** these point at the coordinator's own tools and briefs, not at a skill part.
  - `climb-batch-workflow.js:1651`: the commit stage still asks for the earlier gate's figures.
  - The gather's brief: items for the curator's review.
  - `checker_compare`: it is defined only in the gate's prompt.
  - `climb-batch-workflow.md:323`: a question about a killed gather, which is now settled.
- **A fault in the data:** the landing's list cites "F-434". The landing merged F-434 into F-408, so I used F-408 and F-42.
---
session 23233937-5d9b-4e99-a782-5e1de53a36c5 turns 45 cache writes 86756 reads 2945378 output 15039 labels {'ephemeral_1h_input_tokens': 86688, 'ephemeral_5m_input_tokens': 0}
