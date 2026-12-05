I fixed three of the cold read's six flags in `interpreter.md`, "How walk evaluates a program", and left three, for the reasons below. The lint found nothing, and it is committed as `ac9e59ede`. Across both tasks, `interpreter.md` went from 25,392 to 24,557 bytes.

## The fixes, with reasons

1. **The field that keeps the generic function.** The text said "an object's field". A worker could not tell whether that includes a constructor's parameter, which is a field too. A constructor's parameter takes the instance (F-367). Only a field declared in the object's body keeps the generic function (R-1176). The text now reads: "A field of arrow type declared in an object's body and a declared arrow return type keep the generic value."
2. **The example's call.** The example now writes the call `(pick())(w)`, as R-1036's test does (`XXXGenericFunctionArrowReturnWalk.fss:12`). I did not check by a run that `pick()(w)` parses, so I copied the test's form.
3. **The array literal that is assigned.** The paragraph had two problems.
   - Its opening, "Walk also departs from the rules at an assignment", read as if every assignment fails. "The rules" also pointed back to the rules on numbers.
   - After my first commit, `t` had no declaration. A worker could not tell which variables fail.

   The paragraph is now one sentence: "Under walk, an array literal assigned to a variable of an array type, as `t := [7 8]` for `var t: ZZ32[2]`, is not built into an array: 'Type mismatch assigning' (ledger R-1025)." I also removed its workaround, because the rule is to fix a defect, not to teach a way around it (P-180).

## Each flag
- **Field or constructor parameter:** fixed, as in point 1 above.
- **Brackets around the arrow return type:** left. R-1036's test writes the bare form, `pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half` (line 8), and that test loads. So the bare form parses, and line 77's form with brackets does not conflict with it. I fixed only the form of the call (point 2).
- **The field bullet gives nothing to write instead:** left. The fix that the flag proposes would add a workaround for R-1176 and R-1036.
- **Opening sentence of the array-literal paragraph:** fixed, as in point 3.
- **No declaration for `t`:** fixed, from R-1025's row.
- **Whether a test of the assignment is an `XXX` test:** left. R-1025 already has its expected-failure test, `XXXArrayLiteralAssigned.fss`, so a worker does not need to write one.

## Decision not taken
- **Whether the "write this instead" lines of the other two exceptions should go.** R-1018's bullet says "Write the static argument", and R-1020's bullet says "Declare it at the top level". Both are workarounds in the same list. My fixes did not make them false, so they stay.
  - **Alternatives:** cut both (P-180), or keep both until their rows are fixed.

## For the coordinator
- **R-1025:** I removed its workaround from the skill. The defect is still open and needs a fix plan.
- **R-1176 and R-1036:** they have no "write this instead" line, and I added none. Each needs a fix plan.
- **R-1018 and R-1020:** their bullets in `interpreter.md` still teach workarounds, as above.
---
session e31291c0-396d-4922-b4b1-261171e7bd7c turns 6 cache writes 8921 reads 518397 output 3824 labels {'ephemeral_1h_input_tokens': 8909, 'ephemeral_5m_input_tokens': 0}
