I fixed nine of the cold reader's twelve flags and left three, in one commit, `6bfd6a166`, which is not pushed. The lint found nothing.

One claim rests on reading the code, not on a run. The claim is that an object without static parameters that extends a generic trait brings walk's check when walk loads the program. The automatic permission check refused my test run of that case.

## What a worker would have done wrong, and what the text says now

**`interpreter.md`, walk's departures: the bullet on R-1269.**
- **Would have gone wrong:**
  - The bullet said walk checks a generic type's methods only when an object is made. That seemed to contradict line 69, which says walk checks generic types once at load through a stand-in, one type for all instances. A worker could have written an `XXX` test for a pair that walk in fact refuses at load.
  - It did not say whether an object that extends the trait, but has no static parameters of its own, brings the check.
  - It did not say what happens when walk refuses a pair.
  - The example did not say that `Holds` is a trait or that `Round` extends `Shape`.
- **Now says:**
  - Beyond the stand-in's checks, walk checks a generic type's methods of one name against each other only where an object of the type is made.
  - For a generic object, that is the run's first instance of it.
  - For a generic trait, it is the load of an object without static parameters that extends the trait, or the run's first instance of a generic object that extends it.
  - If walk refuses a pair at an instance, the run stops there with the rule's message.
  - The example now names `Holds` as a trait, with `Round` extending `Shape`.
- **Grounds:** ledger R-1269; `BuildEnvironments.java:1085-1097` (the stand-in's checks) and `:610-634` (the load of an object without static parameters); `Constructor.java:383-395`; the `XXX` test file.

**`compiler.md`, the `widens` refusal.**
- **Would have gone wrong:** my first-task bullet repeated a fact that the code generator's list of refused modifiers already states. It also did not say whether the `typecheck` test replaces the `XXX` test of the wall, so a worker could have left the wall without its `XXX` test.
- **Now says:**
  - The bullet is gone.
  - The list of refused modifiers names `widens` and its written form, `coerce(x: ZZ32) widens = e`, with the error message and ledger R-1255.
  - The wall rule now adds that, beside the `XXX` test, a `.test` file with the `typecheck` key and no `compile` asserts that the parser and the checker accept the construct.
- **Grounds:** F-437, and the two tests that exist side by side in the tree.

**`compiler.md`, "Imports".**
- **Would have gone wrong:**
  - "On-demand import" was not defined.
  - "Signature" was unclear.
  - The fix offered for two clashing imports only fitted the case of a worker's own declaration.
  - "Library" could mean any api that the component imports.
- **Now says:**
  - It defines an on-demand import as `import A.{...}`.
  - The clash is declarations of one name at the same parameter types, as `import A.{...}` beside `import B.{...}`. The fix is to leave the name out of one import with `except`, and the next bullet gives that clause's limit.
  - The own-declaration case names the library that every component imports without naming it.
- **Grounds:** F-429.

**`compiler.md`, "The checker's time".**
- **Would have gone wrong:** "no stage before it" had no clear meaning, because the type hierarchy and the type check are both stage 1.
- **Now says:** "where every error of the first stage below is an 'Ambiguous call' among the component's own declarations".
- **Grounds:** `StaticChecker.java:219-220`, `:257-261` and `:282-286`.

## Each flag and what I did

| Part and passage | What I did | Ground or reason |
|---|---|---|
| `interpreter.md`: it read as if walk checks no method of a generic type at load (high) | Fixed | Stand-in code and R-1269 |
| `interpreter.md`: unclear whether an object without static parameters that extends the trait brings the check | Fixed: it brings the check at load | Read in the code; the test run was refused |
| `interpreter.md`: `Shape`, `Round` and `Holds` not declared | Fixed | The `XXX` test file, lines 5-12 |
| `interpreter.md`: what happens at the instance | Fixed | R-1269: the run stops with the rule's message |
| `compiler.md`: the form of `widens` | Fixed | `WideningCoercionModifier.fss:6` |
| `compiler.md`: does the `typecheck` test replace the `XXX` test? | Fixed: it comes beside it | Both tests exist |
| `compiler.md`: "on-demand imports" and "signature" | Fixed | F-429 |
| `compiler.md`: which library | Fixed | F-429 |
| `compiler.md`: no fix given for two clashing imports | Fixed | F-429 |
| `compiler.md`: "no stage before it" | Fixed | `StaticChecker.java` |
| `compiler.md`: repeat the held-error rule in "Overloads:" (low) | Left | It would state the same fact twice. A test pinned to the wrong message shows the actual message when it fails. |
| `tests-writing.md`: warn against names ending in `Syntax` (low) | Left | Line 44, just above, already says the harness skips such files. |

## Decisions not taken

None. No fix changed what a rule means.

## For the coordinator

- **Unrun claim:** the probe program for the extender without static parameters is at `/tmp/claude-0/s/434794397215/scratchpad/p1/NonGenericExtender.fss`. Running it under walk would confirm the claim from the code reading.
- **Possible workaround:** in the "Imports" bullet, "Leave the name out of the whole import" (R-813) still stands from before. The admission flagged it as a possible workaround for a defect. My new `except` sentence is about a correct refusal, not a defect.
---
session 23233937-5d9b-4e99-a782-5e1de53a36c5 turns 39 cache writes 33850 reads 3965210 output 15182 labels {'ephemeral_1h_input_tokens': 33790, 'ephemeral_5m_input_tokens': 0}
