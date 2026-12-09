I fixed all 11 flags of the cold read; I left none, deleted none and took no decision of meaning. They are in one commit, `4d6b72b7bb`, not pushed, and the lint shows no hits. One test in the tree now disagrees with the new text: R-713's walk test still asserts the refusal. It is under "For the coordinator".

## What changed for a worker, across both tasks

**The tuple trap (`compiler.md`, "Traps of the compiled path")**
- Before: a worker gave two names to an object's method overloaded at a pair and at another type. That workaround is no longer needed: the method now loads with the verifier on.
- Now: the text lists two remaining tuple forms. The lead sentence says that each fails "with another Java exception", so a worker does not expect a `VerifyError` from them.

**The `tint` pair (`compiler.md`, "The checker's gaps")**
- Before: the text said that no decision said which path is right, and to assert neither answer in a test.
- Now: "The pair is valid: no static argument is `Bottom` (P-48), so `Box[\Bottom\]` is in neither domain. The checker's refusal is a defect (ledger R-786). A test of the pair asserts that it is valid, as an `XXX` test (`tests-writing.md`)."

**Walk's choice among overloads (`interpreter.md`, "How walk evaluates a program")**
- Before: a worker read walk's comparison of declared domains as walk's rule in every case. A worker who met 'Ambiguous coercion' could not tell that walk departs from the rules there.
- Now: a two-item list.
  - If the overloads apply without coercion, and one declared domain lies strictly inside the other, walk compares the declared domains.
  - Otherwise, walk compares each declaration's instance at the call. Where the overloads apply only with coercion, this departs from the rules.

**The coercion tie (`interpreter.md`, walk's departures from "Numbers")**
- The tie is now an item in that list of departures. The list already says that a test asserts the rules' answer, as an `XXX` test.
- The item names the message, 'Ambiguous coercion', and gives an example: the call `pick(i, b)`, from the probe `CoercedTieBox.fss`.
- It says that the case holds for a numeral and for a value that converts. By the rules, the call runs the more specific declaration (P-46). Against the one library, the checker accepts the call.

**R-713's pair (`interpreter.md`, "What walk checks")**
- Before: the text said "no decision" on this pair. The pair stood after the list of walk's departures, so a worker who scanned the list missed it.
- Now: the pair is an item in that list. The text says that the pair is valid, and that walk's refusal is a defect (P-45, ledger R-713). A test of the pair asserts that it loads, as an `XXX` test.

## Each flag

**`compiler.md`**
- **The tuple lead sentence** (low): taken. The rows R-1055 and R-1056 give `ClassCastException` and `NoSuchMethodError`.
- **"no instance is `Bottom`" reads two ways** (medium): taken. P-48 says "A type parameter that a call's arguments do not fix takes its bound, never `Bottom`". So the text now says "static argument", in two sentences.
- **P-48 not stated** (medium): taken by the same sentence. The rule is now in the text, and P-48 only names the source.
- **What a test of `tint` asserts** (low): taken. The ground is `tests-writing.md`, "How a defect is recorded", way 2. The tree's test `compiler_tests/XXXExclusionExcludingBoundsBox.test` has this form.

**`interpreter.md`**
- **"Otherwise, and among…" reads two ways** (low): taken. The two ways are now a list.
- **What "matches" means, and that walk stops** (high): taken. The text now gives the condition, the message and an example call. The ground is F-349 and the C5 probe's report, sections 2 and 8.
- **"narrower"** (medium): taken. The text now says "more specific declaration", the skill's word.
- **"The rules run"** (medium): taken. The text now says "By the rules, the call runs…".
- **Numeral or any coerced value** (medium): taken. The text says that the case holds for both. The probe's example uses a `ZZ32` value, and its report names numerals too.
- **No row, no test form, and the compiled path** (medium): mostly taken. The tie is in the list of departures, so the list's test rule applies to it, and the text gives the checker's acceptance. Parts not taken:
  - No ledger row exists yet, so the item names none.
  - I added no form for a program to write in its place, because that would teach a workaround of a defect.
  - The probe did not try a compiled run, so the text says nothing about one.
- **R-713 outside the list, and its test** (low): taken. The pair is in the list, with the test form.

## Decisions not taken

None. No fix changes what a rule means. The test sentences follow the existing rule of `tests-writing.md`, way 2.

## For the coordinator

- **R-713's walk test asserts the defect.** `ProjectFortress/tests/OverloadTwoBoundsClosedTraitExclusionWalk.test` is a plain test with `load_exception_contains=fails the Meet Rule`. It fails if the defect is fixed, and it disagrees with the skill's new test sentence. It should become an `XXX` test that asserts the rules' answer.
- **The coercion tie has no ledger row.** The draft is in `compile-ladder/plan-39/probes/c5-max/REPORT.md`, "8. Defects". When it is filed, add its number to the new item in `interpreter.md`, after 'Ambiguous coercion'.
- **R-1353 has no sentence in the skill.** It is the compiled dispatch arm for a generic member whose one parameter is a pair, which dies at its call. Its fix needs your plan.
---
session 2c2d7f02-5e78-4daf-a14e-12761de19aa9 turns 17 cache writes 24521 reads 1101489 output 9813 labels {'ephemeral_1h_input_tokens': 24499, 'ephemeral_5m_input_tokens': 0}
