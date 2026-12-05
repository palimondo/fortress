I brought `interpreter.md` in line with climb batch 37b's landing in one commit. Three sentences described walk behaviour that the batch fixed, and they now match the tree. Nothing was installed in `revival-changes.md`, because the orientation update admitted no entry. The lint found nothing.

## The changes, with reasons

All three are in `references/interpreter.md`, "How walk evaluates a program".

1. **Generic function as a value.** The text said that an immutable top-level variable of arrow type keeps the generic function and does not take its instance. Walk now gives that variable the instance.
   - The main sentence now ends: "a parameter, a local or top-level variable declared with the type, or an assignment."
   - The exceptions list keeps the two cases that are still open: "An object's field of arrow type and a declared arrow return type keep the generic value. So for `pick(): Vector[\RR64,3\] -> Vector[\RR64,3\] = half`, `pick()(w)` runs for a `w: Vector[\RR64,2\]` (ledger R-1176, R-1036)."
   - Grounds: F-367, and R-1019, fixed at `7ae58b5ef`.
2. **Numeral type as a bound or a `typecase` arm's type.** The text said that walk loads and runs it. Walk now refuses both at load (`BuildEnvironments.java:1229-1239`, which I read). The item is removed from walk's list of departures on numbers. Grounds: R-1135, fixed, and F-341.
3. **A block `var` bound to an array literal.** The text said that the `var` is immutable, and it gave a workaround. The `var` is now mutable, so the item and its workaround are removed. The one remaining case now reads: "Walk also departs from the rules at an assignment. An array literal assigned to a variable, as `t := [7 8]`, is not built into an array: … (ledger R-1025). …" Grounds: F-368, and R-1024, fixed.

## Commit
- `bae70bede`: `interpreter.md` (25,392 → 24,615 bytes) and a new section in `sources.md` for this landing.

## Sentences already true
- **`tests-writing.md`, the superscript bullet.** It does not list walk's postfix forms, so the postfix rule (`n^2!` runs, `a[1]^2!` is refused) has no sentence to change.
- **P-174's cut.** No skill sentence names R-1135 except the one that I removed. `revival-changes.md` says "Write a numeral type only as the parameter type of a coercion or an operator", and that now holds on both paths.

## Decision not taken
`compiler.md`, "Traps of the compiled path" (line 147, R-964) says: "Walk stops on the same clause when it evaluates the `typecase`, with the same message." I left it unchanged.
- The code still raises 'typecase match failure!' for an untyped name in a tuple pattern (`Evaluator.java:1532`).
- But F-417 says that walk now binds such names by position. Whether walk still stops on `(x, y: ZZ32)` depends on how the parser represents `x`.
- I tried a walk probe, but this headless session cannot get approval to run it.
- **Alternatives:**
  - keep the sentence (what I did);
  - cut the walk clause after a run shows that walk does not stop;
  - cut "Give each binder a type" as a workaround for a defect (P-180).

## For the coordinator
- **The data asks to change "`revival-changes.md`'s entry for R-1006".** No such entry exists, and the skill never cites R-1006. The finding is about F-363, R-1163 and PLAN, which are not part of the skill. I changed nothing.
- **The data says the skill updates for the two earlier landings have not run.** That is out of date: the commits for climb batches 36b and 37 are in (`895766882` to `ab40bfb7c`), and no `asFloat` passage remains in the skill's parts.
- **R-1025's sentence still teaches a workaround** ("Bind the literal to an immutable name … and assign the name"). Under P-180 a defect is fixed, not taught as a workaround, so you may want to plan its fix.
- **Points that are not about the skill's text:** `compoundArray`, the review's process findings, and the wait for `/home/user/fortress-base37b` to be removed.
- **The regression quiz, case 37** still says that `(first, ZZ32)` binds the whole selector (R-1065, now fixed). The admission names this point too.
---
session e31291c0-396d-4922-b4b1-261171e7bd7c turns 36 cache writes 69368 reads 2327248 output 13536 labels {'ephemeral_1h_input_tokens': 69306, 'ephemeral_5m_input_tokens': 0}
