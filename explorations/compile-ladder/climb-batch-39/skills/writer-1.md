I fixed four sentences in the `fortress-repo` skill so they match the landing. They are in one commit, `f37ab64fa8`, not pushed. Nothing was installed from the orientation update: its admission admitted no entry, so its judge did not run.

## Commits

- `f37ab64fa8` "fortress-repo: climb batch 39 run 1 landing: the pair-overload tuple trap removed, walk's choice with coercion by instances, tint and R-713's pair valid". It changes `compiler.md`, `interpreter.md` and `sources.md`.
- The lint reported no hits on the final files.

## Sentences changed

1. **`compiler.md`, "Traps of the compiled path", the tuple bullet.**
   - Was wrong: it said that an object's method overloaded at a pair and at another type fails the JVM's verification, and told the reader to give the two methods two names. Since rung P, such a method loads with the verifier on, so the workaround is not needed.
   - Now: that item is removed. "These three tuple forms fail:" now says "These two tuple forms fail:". The two that remain are R-1055 and R-1056.
   - Ground: F-453, F-378, row R-1054 (fixed at `85e55f6722`).
2. **`compiler.md`, "The checker's gaps", the "Overloads:" bullet, on `tint`.**
   - Was wrong: it said that no decision says which path is right, and to assert neither path's answer in a test. F-277 and row R-786 say the pair is valid.
   - Now: "The pair is valid, since no instance is `Bottom` (P-48), so the checker's refusal is a defect (ledger R-786)."
   - Ground: F-277, R-786, P-48.
3. **`interpreter.md`, "How walk evaluates a program", the choice among overloads.**
   - Was wrong: it presented walk's choice by declared domains as walk's rule in every case. When the overloads apply only with coercion, walk compares instances, and that causes a tie that is a defect.
   - Now: "To choose among overloads that apply without coercion, walk compares their declared domains where one lies strictly inside the other. Otherwise, and among overloads that apply only with coercion, it compares the instances that the call makes. With coercion, a generic declaration ties with a narrower one that its instance at the call matches: 'Ambiguous coercion'. The rules run the narrower one (P-46)."
   - Ground: F-26, F-349, P-45 (the new departure), P-46. I checked it against the code: `OverloadedFunction.bestMatchWithCoercion` compares the instance domains (`getDomain`), then `mostSpecificThroughOthers`, then gives the error.
4. **`interpreter.md`, "What walk checks", R-713's pair.**
   - Was wrong: it said "No decision says which is right. Assert neither path's answer in a test."
   - Now: "The pair is valid, so walk's refusal is a defect (P-45, ledger R-713)."
   - Ground: F-277, row R-713.

I added four lines to `sources.md`, under a new heading "Climb batch 39's run 1 landing, 2026-12-09".

## Lines already true, or not placed

- The skill had only one passage on walk's choice by declared domains, sentence 3. The F-26 line needed no other change.
- `sources.md:1403` names R-1054 among "the three tuple forms". It is a dated history line, so I left it.
- I did not place C82, C95 and C99 (rows owed, session traps, the boot note). The data sends them to the coordinator.

## Choices and decisions not taken

- **The test instruction in sentences 2 and 4.** I removed "Assert neither path's answer in a test". It rested on "no decision", which the record contradicts. This changes what a test may assert.
  - The alternative is to say that a test asserts the valid answer as an `XXX` test. That is the tree's form for R-786: `compiler_tests/XXXExclusionExcludingBoundsBox.test`.
  - Or put the old instruction back until the coordinator rules.
- **The tie in sentence 3 has no ledger row yet.** The C5 probe's draft row is not filed. So the new sentence names no row. It states the defect, with no workaround.
- **The positional rule.** P-45 keeps the positional rule, where F-75 and the review queue call its scope the curator's to decide. The entries report names this, and I changed nothing.

## For the coordinator

- When the C5 probe's row is filed, add its number to `interpreter.md`, "How walk evaluates a program", after 'Ambiguous coercion'.
- R-1353 is a new open row with no sentence in the skill. On the compiled path, a dispatch method's generic arm dies at its call when the member's one parameter is a pair, as `g[\T extends Object\](p: (T, T))` beside `g(x: Any)`. I added no sentence, so it needs your plan for its fix.
- No other skill names R-1054, `tint`, R-713 or walk's choice by declared domains, so no other skill disagrees with these changes.
- The two session traps (C95) are about how agents work, not about the tree.
---
session 2c2d7f02-5e78-4daf-a14e-12761de19aa9 turns 24 cache writes 67647 reads 1410816 output 11682 labels {'ephemeral_1h_input_tokens': 67611, 'ephemeral_5m_input_tokens': 0}
