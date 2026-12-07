# Cold read: fortress-repo, parts changed since fd17be39a

Skill: `fortress-repo`, read as a worker new to the repository. Base: `fd17be39a`. Head: `07d09044f`. Parts: `references/compiler.md` (lines 55-56, 187, 247), `references/interpreter.md` (line 82), `references/tests-writing.md` (line 45).

## 1. The lint

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/tests-writing.md

Output, whole: nothing. Exit status 0. No hits.

## 2. What I would do differently, section by section

- `compiler.md`, "What the compiled path cannot compile yet" (lines 55-56). I would not expect a coercion with the modifier `widens` to compile on either library. I would expect the compile to stop with 'Don't know how to compile this kind of FnDecl.'. I would test the parse and the check of such a coercion with a `.test` file that has the `typecheck` key, after the form of `parser_tests/WideningCoercionModifier.test`. Limits I cannot state: whether that test replaces the `XXX` compile test that line 95 and `tests-writing.md` ask for a wall, or comes beside it; and the written form of the modifier.
- `compiler.md`, "The checker's gaps", Imports (line 187). I would expect 'There are multiple declarations of X' in two more cases: two `import A.{...}` that both bring X at one set of parameter types, and my own operator, function or `assert` at a library declaration's parameter types. I would rename my own declaration. Limits I cannot state: whether the name must match too; which library is meant; the remedy for two imports; and why line 188's case (my own `-` at an imported api's parameter types) reaches the code generator instead.
- `compiler.md`, "The checker's time" (line 247). Where every type-check error of a component is an 'Ambiguous call' among its own declarations, I would expect the checker to print the overloading check's refusal instead, if that check refuses them. I would read a count table or a compile error with that in mind. Limits I cannot state: what "no stage before it" covers, since stage 1 holds both the type hierarchy and the type check.
- `interpreter.md`, "What walk checks", departures (line 82). I would expect walk to load an invalid pair of methods in a generic object, or in a generic trait, when the run makes no instance. To see walk refuse such a pair, I would make an instance in the test. An `XXX` test of the miss would make none. Limits I cannot state: how this fits line 69, which says walk checks a generic type once at load through a stand-in; whether a non-generic object that extends the trait triggers the check at load; and what walk does at the instance.
- `tests-writing.md`, "Where a test goes, and how it passes" (line 45). I would assert a parse error under walk as a refusal at load, with `load_exception_contains`. No limit is missing, but see the gotcha with line 44.

The second question (repair history, or detail that changes no action) finds nothing in the changed text. The change removed the old R-780 sentence of `interpreter.md` and added no provenance.

## 3. The flags

### `references/compiler.md`

**F1. Line 56.** "a coercion with the modifier `widens`"
- Kind: a term not defined where it is used.
- Problem: no part of the skill says what `widens` is or where it is written, so a worker cannot tell such a coercion in a program, or in a library edit, from a plain `coerce`.
- Confidence: low.
- Fix: define the term by its form. For example: "a coercion declared with the modifier `widens`, as `widens coerce(x: ZZ32) = ...`". The writer confirms the form.

**F2. Line 56.** "Assert its front end with a `typecheck` test, as `parser_tests/WideningCoercionModifier.test` does."
- Kind: a sentence that reads two ways, with a term not defined ("front end", and a "`typecheck` test", whose pass rule no part gives).
- Problem: line 95 and `tests-writing.md`, "Writing an `XXX` test", tell the worker to record a wall with an `XXX` compile test. This sentence does not say whether the `typecheck` test replaces that test or comes beside it, so a worker may leave the wall unasserted, or write a compile test that stops at the wall. It also puts an instruction inside a list of constructs.
- Confidence: medium.
- Fix: restate, after the list: "A test that needs a coercion with `widens` stops at the type check: give its `.test` file the `typecheck` key and no `compile` or `link`, as `parser_tests/WideningCoercionModifier.test` does." Then say whether the wall also needs its `XXX` compile test.

**F3. Line 187.** "two declarations of one signature that two on-demand imports bring"
- Kind: a term not defined where it is used.
- Problem: "on-demand import" is the specification's word and no part defines it, and "signature" may or may not hold the return type, so the worker must search or guess which imports and which declarations clash.
- Confidence: medium.
- Fix: restate: "two declarations of one name and one list of parameter types that two imports with the three dots written bring, as `import A.{...}` beside `import B.{...}`".

**F4. Line 187.** "for a component's own `opr`, function or `assert` at a library declaration's exact parameter types"
- Kind: a sentence that reads two ways.
- Problem: it leaves the same name unstated, does not say which library (the compiler's prelude, the one library, or any imported api), and so seems to contradict line 188, where a component's own `-` at an imported api's parameter types passes the checker and stops the code generator (R-814). A worker cannot predict which of the two errors its program gets.
- Confidence: medium.
- Fix: restate: "and for a component's own operator, function or `assert` with the name and the parameter types of a declaration of the library that the compile uses (the compiler's prelude, or the one library with `FORTRESS_LIBRARY=one`)." Then say in one clause how line 188's case differs.

**F5. Line 187.** "Give such a declaration of your own another name."
- Kind: a gotcha left out.
- Problem: the remedy covers only the second case. Two imports bring no declaration of the worker's own, so the worker must find `except` by itself, and `except` does not leave out an infix operator (line 188).
- Confidence: medium.
- Fix: restate: "For two imports, leave the name out of one of them with `except`, as above; this does not work for an infix operator (below). For a declaration of your own, give it another name."

**F6. Line 247.** "and no stage before it found one"
- Kind: a sentence that reads two ways.
- Problem: stage 1 holds both the type hierarchy and the type check, so no numbered stage comes before the type check, and "one" can be read as an error or as an 'Ambiguous call'. A worker cannot tell whether an error of the type hierarchy, or of a phase before the checker, blocks the exception.
- Confidence: medium.
- Fix: restate: "In a component, where the type hierarchy has no error and every error of the type check is an 'Ambiguous call' among the component's own declarations, the overloading check still runs."

**F7. Line 247.** "If it refuses the set of declarations, its refusal is reported in place of those errors."
- Kind: a gotcha left out (placement).
- Problem: the exception changes the message that a compile of a test program gets, but it sits in "The checker's time", which says that it is for a change of the checker. A worker who writes a `compile_err_contains='Ambiguous call'` test of its own overloads does not read this section, and its test goes red.
- Confidence: low.
- Fix: add one sentence where a test writer looks, in "The checker's gaps", "Overloads:": "Where a compile's only errors are 'Ambiguous call's among the component's own declarations, and the overloading check refuses those declarations, the compile prints that refusal in their place. Pin that message in a test."

### `references/interpreter.md`

**F8. Line 82.** "It checks a generic object's methods only when the run first makes an instance of the object"
- Kind: a sentence that reads two ways (the change makes line 69 look wrong).
- Problem: line 69 says that walk checks a trait or object with static parameters once at load, through a stand-in, and skips there only two functional methods whose parameter types mention a symbolic type. Read alone, the new sentence says that walk checks no method of a generic type at load, and it says "methods", not "functional methods". A worker would write an `XXX` test of a pair that walk does refuse at load.
- Confidence: high.
- Fix: restate: "It checks the pairs that the stand-in skips only when the run first makes an object of the type: an instance of the generic object, or an instance of an object that extends the generic trait. So where the run makes none, an invalid pair loads, ..."

**F9. Line 82.** "and a generic trait's only in an object of the trait that the run makes"
- Kind: a sentence that reads two ways.
- Problem: "an object of the trait" can be an object declaration that extends the trait or an instance of one. For a non-generic extender, as `object O extends Holds[\ZZ32\]`, the worker cannot tell whether the declaration alone brings the check at load, or only the first `O()`, so it cannot build the program of an `XXX` test of the miss.
- Confidence: medium.
- Fix: restate as in F8, and add: "A non-generic object that extends the trait brings the check at load" (or "at its first instance"), whichever holds.

**F10. Line 82.** "as `which[\T extends Shape\](self, x: T): T` beside `which[\U extends Round\](self, x: U): Round` in `Holds[\S\]`"
- Kind: a term not defined where it is used.
- Problem: `Shape`, `Round` and `Holds` are not declared. The Return Type Rule refuses the pair only if `Round` extends `Shape`, and whether `Holds` is a trait or an object decides which half of the first sentence applies.
- Confidence: low.
- Fix: restate the tail: "in the trait `Holds[\S\]`, where `Round` extends `Shape`, which the Return Type Rule refuses (ledger R-1269)."

**F11. Line 82** (the whole bullet, which replaced the R-780 text).
- Kind: a gotcha left out, and a claim a worker could not check.
- Problem: the bullet no longer says what walk does when the run makes the instance: whether it then judges the pair by the rules at the instance's static arguments, and what it prints. The text that it replaced said that a valid pair could stop the run there with 'at least one pair of parameters must have excluding types'. A worker who meets that stop cannot tell whether it is a known gap.
- Confidence: low.
- Fix: add one sentence, for example: "When the run makes the instance, walk judges the pair at its static arguments, and a refusal stops the run with the message of a refusal at load." If R-780 still holds, keep its sentence beside the new one.

### `references/tests-writing.md`

**F12. Line 45.** "or a static error of the parse or of a later phase before the run"
- Kind: a gotcha left out.
- Problem: a parse error now counts as a refusal at load, and line 44 says that the harness skips a file whose name ends in `Syntax.fss`. A worker who names a parse-refusal test by its topic, as `BadSpacingSyntax.fss`, gets a test that never runs and never fails.
- Confidence: low.
- Fix: add after the sentence: "Do not end the name of a test of a parse error with `Syntax`: the harness skips such a file."

## 4. The undefined terms

- `widens`, the modifier of a coercion: `compiler.md:56`.
- "front end": `compiler.md:56`.
- "`typecheck` test" (its pass rule; the key alone is listed in `tests-writing.md:58`): `compiler.md:56`.
- "on-demand imports": `compiler.md:187`.
- "signature": `compiler.md:187`.
- "an object of the trait": `interpreter.md:82`.
- `Shape`, `Round` and `Holds` in the example: `interpreter.md:82`.

## 5. The gotchas

- `compiler.md:56`: the worker writes only a `typecheck` test for a `widens` coercion and leaves the wall without its `XXX` test, or writes a compile test that stops at the wall.
- `compiler.md:187`: two imports with the three dots clash, and the worker looks for a declaration of its own to rename; it must find `except` alone, which fails for an infix operator (line 188).
- `compiler.md:187-188`: the worker cannot predict whether its own operator at an imported declaration's parameter types gives 'There are multiple declarations' or the code generator's stop.
- `compiler.md:247`: the worker pins 'Ambiguous call' in a `compile_err_contains` test of its own overloads, and the compile prints the overloading check's refusal instead.
- `interpreter.md:82`: the worker takes every method pair of a generic type as unchecked at load, against line 69, and writes an `XXX` test of a pair that walk refuses at load.
- `interpreter.md:82`: the worker declares a non-generic object that extends the generic trait, and cannot tell whether that brings the check at load.
- `interpreter.md:82`: a valid pair stops the run at the first instance, and no text says whether that is a known gap.
- `tests-writing.md:45` with `:44`: a test of a parse refusal named `...Syntax.fss` is skipped by the harness.

## 6. The count

Flags: 12. High: 1 (F8). Medium: 6 (F2, F3, F4, F5, F6, F9). Low: 5 (F1, F7, F10, F11, F12). Lint hits: 0.
