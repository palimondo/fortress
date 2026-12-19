<!-- The orientation workflow's sources mapping, update mode, for climb batch 42's run 1 landing: each passage of the orientation that changed, its old words, its new words, and the entries and evidence behind the change. -->

# Sources mapping: climb batch 42, run 1

The base is the skill's `references/revival-changes.md` at `009b9596fa`, read at `main` `d581c06e08` (21,297 bytes, 122 lines). The new file is 21,392 bytes (+95), 123 lines. No heading is new, renamed or merged. Two passages of "Static parameters, `where` clauses and sizes" are rewritten. One list item is added.

## "Static parameters, `where` clauses and sizes": the `where` forms built

- **Old:** "**Three `where` forms are built (P-151):**", with three items. The third item ended with a full stop.
- **New:** "**Four `where` forms are built (P-151):**". The third item now ends with a semicolon. A fourth item follows: "a size condition or equation, decided wherever its sizes are numerals."
- **Why:** P-151 now names a fourth form built. A reader takes the list for all the forms built, so with three items a size condition reads as not built.
- **Entries:** P-151 (its title names the fourth form, "a size condition or equation where its sizes are numerals"); F-547 ("It builds P-151, the `where` forms built").
- **Evidence:** `compile-ladder/climb-batch-42/RECORD.md:335` (rung Z); `record-landing/entries-report.md:231`; the admission, "Passages to remove or rewrite", 1.

## "Static parameters, `where` clauses and sizes": walk's dotted call, narrowed

- **Old:** "walk runs a dotted call that breaks a method's condition (R-777, R-1313)."
- **New:** "walk runs a dotted call that breaks a method's `T extends SomeTrait` constraint (R-777, R-1313)."
- **Why:** walk now refuses a dotted call that breaks a method's size condition. It still runs one that breaks a constraint of the form `T extends SomeTrait`. The first item of the same list already names that form, so the line uses it and needs no new term.
- **Entries:** F-433, F-446, F-547; R-1313's note, "The factory now decides size conditions, not trait constraints". Rows R-777 and R-1313 stay open.
- **Evidence:**
  - The code: `GenericMethod.Factory.make` calls `EvalType.checkConditions` on the method's `where` clause (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/GenericMethod.java:69-81`).
  - The admission's two probes under walk on the landed code: a size condition refused at the call, 'Method m is not applicable: its where clause requires 1 > 1.'; a trait constraint run clean, 'trait constraint broken: 1'.
  - `ProjectFortress/tests/SizeConditionMethodRefusedWalk.fss`, R-777's shape at a size condition, passed on the merged tree (`RECORD.md`, "The tests on the merged tree").
  - `RECORD.md:336` (rung Z).

## The fix round

The fix round changed no text of the orientation. `preserve.md` finds its one failure outside the orientation: the area parts do not yet hold F-547's detail. `quiz-grade-1.md` grades case 22 right, and the new lines did what they were meant to do. The cold read's item 2.12 is about a changed line. It does not say what happens to a size condition whose sizes are not numerals. The other cold-read items are about sentences that this update did not change.

## For the skill writer: F-547's detail in the area parts

The new fourth form points to `compiler.md`, "The checker's gaps". Until the area parts hold F-547's detail, that pointer leads to `compiler.md:177`, which says that the compiled code does not check a type's constraint. Install the orientation's fourth form together with these changes:

- `compiler.md`, "The checker's gaps", `:177` (the admission's item 3).
- `compiler.md`, "The checker's gaps", "A `where` clause's constraint:" and "Sizes:": the checker decides at a call whose static arguments it infers, at a type's use and at every coercion. At a call or a coercion, it accepts a condition on sizes that are not numerals only where a `where` clause around it states the same condition. It leaves such a condition at a type's use to the instance. It does not decide a call whose static arguments are written (R-1539). The ASCII `<=` and `>=` parse, and an exponent may be any bracketed size. The overloading check reads no condition.
- `compiler.md`, "The runtime": the class loader decides a type's size conditions from the template's translation data, and refuses a failed one with a `java.lang.Error` (F-547, F-181).
- `interpreter.md`, "What walk checks": walk decides a size condition at each instance. It forms no member whose condition fails there. So a call of such an inherited functional method fails as if no overload matched (F-547).

## For the skill's `sources.md`

Add a section of its own, as the earlier updates have, "Climb batch 42's update, 2026-12-19", with these lines:

- "Static parameters, `where` clauses and sizes", 2026-12-19: the list of built `where` forms gained a fourth item, a size condition or equation. Sources: P-151's title as climb batch 42 changed it; F-547.
- The same section, 2026-12-19: walk's silent defect at a dotted call narrowed to a `T extends SomeTrait` constraint. Sources: F-433, F-446 and F-547; R-1313's note of climb batch 42; `tests/SizeConditionMethodRefusedWalk.fss`.
