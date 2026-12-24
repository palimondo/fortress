# Skeptic's report on rung L: walk's imports, a field that holds a function, a pair beside self, two generics at one domain

Judged: d15173bb3c, on 4b11603bae. Verdict: **approved**, with three commits of mine: one repair of walk, and two that give the gaps beside the rung their tests and rows.

The five steps are right. In some forty programs of my own the new walk answers what the compiled path answers, or refuses what it refuses, at every construct that the rung changed. The differences that I found stood on the base too.

## What I attacked, and with what

Each program ran under walk on the rung's build and compiled on the one library with the base's compiler, which the rung does not change. Where the two differed, or where the answer was new, it ran on the old code as well.

**Imports.** Functions, operators (`+`, `|x|`, one of the program's own), traits and objects of the library's names, imported by name, on demand, by an alias and beside an `except` clause; one operator from two imports by name and the library; an api whose trait extends an aliased trait of a second api; an api of a dotted name; a component that exports an api and declares its types; an own `Maybe`, `Nothing` and `Just` in a `typecase`, beside a component that uses the library's; a name that is a method of an object, a function of its own and an import; aliases that are library names (`even => floor`).

    walk: 7 7 / 8 8 / 5 5 / true true / 77 77 / 2 2.0 / A A / B B / 3 3 / A hue A hue / meth meth     compiled: the same
    walk: own maybe (three times) / nothing nothing / just 3 just 3 / other other                     compiled: the same

Two programs that call a function by an alias run under walk alone, as NEW-L-1 says, and one that also writes an array literal does not compile.

**A field that holds a function.** A value parameter and a field of the body, written, unwritten, mutable and assigned in an `atomic` block, generic, over a pair, and one that holds a constructor; applied under a superscript, twice, three items in a row, by `self.h`, in a loose juxtaposition, in a function expression, a local function, a loop, a `typecase`, a `try` and a reduction; a string, a number, `n()` and `n(1, 2)` where the field holds a number; a field that defines an inherited abstract field or getter; a method of an object expression of the name of a field around it. Walk and the compiled path agree on each, the two refusals included, but for two programs that the compiled path does not take: the one with mutable fields in an `atomic` block, whose field `c = Box` for a generic object `Box` is a static error (R-1021), and the object expression (R-375). Walk's answers there are right by the text. A field and a method of one name, which the new set `arrows` could confuse, is refused by the phase that both paths share ('Getter/setter declarations should not be overloaded with method declarations').

**A pair beside `self`.** Varargs parameters of numbers and of pairs, a method's own static parameters at a pair and at `()`, a trait's type parameter at a pair, operators with the pair on either side, `IN`, a type assumption, elements that convert, an `override` at `(Any, Any)`, two supertraits of which one declares the pair and one the two parameters, and one object that declares both with return types that fit only if the two are apart. The base refused that last program and a trait with both ('fails because their parameter lists have the same types'); the rung runs both as the compiled path does. One line, an object made over `()`, dies compiled by R-1709, rung V's.

**Two generics at the written static arguments.** Three declarations of a name, sizes, functional and dotted methods, an inherited method, a pair written as one value and as two arguments, `Any`: as compiled. The instance as a value, `k = mk[\()\]`, runs under walk and dies compiled (finding 5).

**Programs of `compiler_tests/` and `one_library_tests/`.** The 82 that import by name or with `except`, or hold a field of an arrow type, ran under the new walk: 53 pass. The others are expected failures and refusals of the checker, need an api that has no component, or fail for a reason of walk's own (`Compiled9`, `NamesakeTraitInstance`, `EqualityTest9`, `Compiled5.bp`). Those four I ran on the old code: each fails there in the same way.

## The questions

- **Did the test come first?** Yes. The transcript holds each `Expected failure:` line that the report quotes, the hang with its stack dump at 16:42, before the first edit of the loader at 16:47, and 'OK (287 tests)' at 18:15, after the last build at 17:58.
- **Does each test say what the specification says?** Yes. NEW-L-4's message I saw on both paths: the worker's own compiled run of it had ended at its time limit.
- **Is it where it belongs, and complete?** Yes. The reading of a name by its api is what the team's `TODO` asked for. The gaps beside it are below.
- **The smallest change?** Yes. The large hunk in `DesugarerVisitor.accumulateTraitsAndMethods` is one level of indentation less, after the test `true || !hasApi`.
- **Does it slow anything?** No: one table of the apis' declarations, made once for a program.
- **Has a loud failure become a quiet value?** One. Where two imports declare an operator at the same parameter types, one as a functional method and one as a function, the base hung or stopped, 'Expect all oprefs to be top level'; walk now runs one of the two. The specification makes the program a static error, and the compiled path refuses it. That is R-1147: walk compares two imports' declarations with nothing, and functions of one name have run so all along. The record has a note for the row.
- **Is the record true?** Yes, but for one line number, corrected.

## Findings, and what I did

**1. Walk ran the front of a tight juxtaposition twice where it holds no function.** Repaired in 8110e0e762. `(make().n)(3)`, for a field `n` that holds a number, called `make()` twice, and so did `(number())(3)`; the compiled path calls each once. `Evaluator.forTightJuxt` evaluated the front to see whether it is a function, and then handed the whole expression to `forJuxtCommon`, which evaluated it again. The rung's own new case, `n(3)`, took the same road. The value is now handed on (`Evaluator.juxtapose`). The base did so too. Test: `tests/TightJuxtFrontOnceWalk.fss`, before the repair:

    Expected failure: TightJuxtFrontOnceWalk fails, 'FAIL: 2 =/= 1; the call runs once'; the three XXX tests are green, expected failures
    FAIL: ZZ32: 2 =/= ZZ32: 1; the call runs once
    Tests run: 4,  Failures: 1,  Errors: 0

After it, `harness-one.sh` over the rung's tests, those of `tests/` that juxtapose a value in parentheses or name juxtaposition, and five programs of mine: 'OK (51 tests)'. Compiled, the test runs clean.

**2. An import that gives a function an alias still binds the function's own name**, on both paths, so a unit's own function of that name clashes with it. In name binding, as NEW-L-3 is for types. Row NEW-L-5, `tests/XXXImportAliasBesideOwnFunctionWalk.fss`. The base answered the same.

**3. Walk reads no tuple parameter element by element where it looks for a covering declaration.** Two valid programs that compile and run are refused at load: overloads that a third covers (NEW-L-6, `tests/XXXPairParameterOverlapCoveredWalk.fss`), and bodies that together define an abstract method (NEW-L-7, `tests/XXXAbstractPairCoveredByPartsWalk.fss`). The base refused both.

**4. `tests/XXXImportLocalCollision.fss`, one of the team's, tested nothing**, as the worker saw: its component lacked the `XXX`. I gave it its file's name. It now fails as it was meant to, 'Type name may refer to', and R-1659, which had no reproducer, can name it.

Findings 2 to 4 are in 939b4e3240, with the row texts in `record.md`.

**5. Compiled, an overloaded generic function as a value at a written static argument dies** where two of its declarations take the argument, 'Unable to read serialized data'. Outside the rung, which changes no compiled path; row NEW-L-8 and `compiler_tests/XXXGenericOverloadedValueAtWritten.test`, whose run on the base's compiler ends 'Saw expected failure (Exit code != 0)', 'OK (2 tests)' with its link.

Neither the checker count nor the distance was run: no change reaches the compiled path.
