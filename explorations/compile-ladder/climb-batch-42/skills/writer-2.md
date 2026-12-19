I fixed most of the cold read's flags in one commit, `0f19b4a33a`, and left three unchanged. The lint finds nothing in the changed files, and nothing is pushed.

The most important fix corrects an error of my own from the first task. I put the new type-alias phase after the fold in "The phases". The code runs it before the fold (`PhaseOrder.java:140-150`). It is now phase 4, and the fold is phase 5.

## Fixes, with their reasons

- **`SKILL.md`, "The phases".** Phase 4 now also names the phase in the code, PRETYPECHECKDESUGAR, so a worker can find it in `PhaseOrder.java`.
- **`build-and-caches.md`.** A worker could take the `✎` in `coerce✎ZZ` for an editor's mark. The text now says that the `✎` is part of the name.
- **`compiler.md`, the `where` clause.** "Size condition" was used but never defined. It is now defined with an example: `b <= 4` in `object Word[\nat b\](bits: ZZ32) where { b <= 4 }`. A size equation is one written with `=`.
- **`compiler.md`, "What the code generator does".**
  - A worker had to search for "one registry of class headers". The text now names `FortressClassWriter.getCommonSuperClass` and its file.
  - `CodeGenClassWriter` is now named as a subclass of `ManglingClassWriter`, with its folder.
  - "Fills in a field" could be read as the verb "fill in". The rule now reads: declare a field `static final` only if `<clinit>` alone writes it. A write from another method gives "IllegalAccessError: Update to static final field".
- **`compiler.md`, "The runtime".** A worker could not recognise the loader's refusal. The text now gives its message, "does not meet the where clause of its type". It also says that a test of it sets `run_exits_nonzero=true`.
- **`compiler.md`, "A `where` clause's constraint:".** "Its trait constraints" could be read two ways. It now reads: only the checker checks constraints of the form `T extends SomeTrait`, and the compiled code does not. "Decides" is now "checks" here and in the other new size-condition passages.
- **`compiler.md`, "Sizes:".**
  - "A clause around it" is now "the `where` clause of an enclosing declaration".
  - The text said that the checker "leaves such a condition to the instance". It now says who checks it: the class loader when it makes the class, and walk when it makes the instance.
  - A worker could not tell what the checker does at a call with written static arguments. Now: it does not check the condition, it accepts the call, and the program runs (R-1539).
  - "Any bracketed size" is now "any size in parentheses, as `2^(k-1)`".
- **`compiler.md`, "Running".** A worker did not know what to pass as FROM and TO to `jarcmp_norm.py`. The text now says to pass one string as both, because no path needs replacing. The script's `replace` then changes nothing.
- **`interpreter.md`, "What walk checks".**
  - The list of pairs that keep the team's check also held pairs checked by the three rules. So a worker could not tell which check or message applies. The generic one-parameter pair and the dotted methods now go in the paragraph on the three rules.
  - The text now says what "the instance at their tuple" means: `T` becomes the tuple of the other function's parameter types.
  - A dotted method's receiver is now read as an extra first parameter. This replaces the undefined "Meet Rule for Dotted Methods".
  - The text now says why the subtrait's varargs pair loads, also in an object below the subtrait: the receiver makes the varargs method the more specific at two arguments.
  - The "overlapping rest" message now has its case: only one of the pair has a varargs parameter (`OverloadedFunction.java:736-751`).
  - "Wider" now says "wider parameter types".
  - The text said that walk compares no component with its apis. A worker who left out an api's type alias would expect walk to load the component. It now reads "only at their type aliases", and the load sentence covers members other than a type alias.
  - The size-condition passage no longer says "forms no member". It also adds that walk refuses an instance whose type's own size condition fails: "does not meet the where clause of Word: 9 <= 4."
- **`library.md`.** The alias comparison was in the list of the compiled checker's export check, but it runs on both paths before the checker. It is now a bullet of its own, with its two messages: 'Missing declarations' and 'due to a different declaration of the type alias'.
- **`revival-changes.md`, the fourth `where` form.** The line had no example, and "decided" had no agent. It now reads "as `b <= 4` in `where { b <= 4 }`, checked wherever its sizes are numerals once the static arguments are known". This adds no new sentence, so the admission test does not apply.
- **`tests-writing.md`.**
  - "Name the first declared pair in the key" now says what to match: the message for the pair whose name is declared first in the source text.
  - A Java property file drops the backslash of every value, not only of a regular expression. A key with `[\Any\]` would never match. The text now says to write every backslash of a value twice, as the team's `XXX10a.test` does. It also names `matches` as the check that takes a regular expression.

## Flags left
- **A plain ASM `ClassWriter` (low).** No source says what fails when it loads classes. The sentence beside it already says which writer to use.
- **The overloading check reads no size condition (low).** The record does not say what follows from this for two overloads that differ only in a size condition.
- **The second built `where` form overlaps the fourth (low).** The proposed fix, "`T extends SomeTrait` constraint", would change what the second form covers. A function's size condition on its own static parameters is checked at the call under both forms, so the two do not conflict. The options are to keep both forms as they are, or to narrow the second one by a decision.

## For the coordinator
- R-1539 (the checker accepts a call with written static arguments that breaks a size condition) is now stated as a defect, with no workaround. The fix still needs to be planned.
- I could not find the message for a call of a functional method that walk left out of an instance. The text says only "as when no declaration matches". `tests/SizeConditionFunctionalMethodUnformedWalk.fss` does not assert it.
---
session b9f4739c-7c3e-4aef-be38-bf3bbd878bd3 turns 49 cache writes 54057 reads 5460797 output 22591 labels {'ephemeral_1h_input_tokens': 54003, 'ephemeral_5m_input_tokens': 0}
