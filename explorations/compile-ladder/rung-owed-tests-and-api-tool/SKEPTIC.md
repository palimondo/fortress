# Rung F: what the skeptic attacked

The worker's head: `994c12501e`. Verdict: **approved**, with four repairs of the api tool, each settled by a source. Nothing is contested.

| commit | what |
|---|---|
| `107ae46955` | the written api imports what its contracts name; an import is printed in a form that parses |
| `4462206d0b` | a function over one type under two names is left out |
| `7d064a3431` | a bound whose alias stands for no trait type, at which the repair before it died |
| `2fd88c4ff5` | a function without written types, declared elsewhere as an arrow variable, is left out |
| `8359775029` | two expected failures, for two older defects |
| the commit before this file | the report, the lines for the record, one sentence of Appendix I |

## Findings on step 1, the api tool

**1. The written api held undefined names in contracts** (`nodes_util/ApiMaker.java:134-146` at the worker's head, `importsFromElsewhere`). The tool imported the types that a kept declaration names, and no other name. `h(x: ZZ32): ZZ32 requires { x > level } = x`, where another exported api declares `level`, gave an api that the compiler refuses:

    SaContract.fsi:3:33-36:
        Variable level is not defined.

The names are now collected from contracts too: a variable, a function, an operator, a functional method. The rule is the worker's own, that a written api stands alone.

The longer import then met an older fault of the printer. `FortressAstToConcrete.forImportNamesOnly` broke a long import before its dot, and wrote a lone operator without braces, `import SgPart.opr OPLUS`. `Compilation.rats`, `ImportedNames`, takes neither: 'Syntax Error'. The first fault stood in the worker's reach as well, at a long list of types. Both are repaired there. This is a file beyond the section, and `fortress unparse` uses it too.

**2. One type under two names** (`ApiMaker.java:98-133` at the worker's head, `isElsewhere`, `sameParams`). The tool compared types as they are written; the export check compares them after the aliases are expanded and the imports are bound. With `type Pair = (ZZ32, ZZ32)`, `f(p: Pair)` in the other api and `f(p: (ZZ32, ZZ32))` in the component, `f` stood in both apis, which is R-1227 again:

    Multiple exported API declarations must not be satisfied by a single definition.
    Multiple declarations: {(SaAlias.f,SaOther.f), (SaAlias.g,SaOther.g)}

The same with `import SaPartB.{Held => H}` in either unit. Each type is now read under one name before the comparison (`OneName`). Settled by the Working Draft's sentence and by the export rule. Left: an alias that an exported api only imports, and one that takes a size (`type Sz[\nat n\]`), are compared by name.

My first form of this repair died at `[\T extends InBound\]` with `type InBound = ZZ32 -> ZZ32` (`tests/TypeAliasNotTraitRefused.fss`), found by running the tool over the whole tree. Repaired, with its assertion.

**3. A function without written types, declared elsewhere as an arrow variable.** `foo(s) = 1` for `foo: String -> ZZ32` checks clean, and the tool refused the component, 'The return type of foo is required'. For a function's declaration it already took the untyped parameter. `compiler_tests/Compiled5.bk.fss` has this shape.

**The tests.** All in `ApiMakerJUTest`: `testNamesOfContracts` and `testTypesUnderTwoNames` are new, and `under` and `back` stand in `testDeclarationsOfOtherApis`.

- Echoed: "Expected failure, on the worker's ApiMaker and printer: testNamesOfContracts (the import holds Held alone) and testTypesUnderTwoNames (byName and four others stay)".

      1) testNamesOfContracts: the written api expected:<...{ Held, level, opr OTIMES } import AmRule.{ opr OPLUS } import AmLong. {...> but was:<...Held...>
      2) testTypesUnderTwoNames: the written api expected:<...> but was:<... byName(p: (ZZ32, ZZ32)): ZZ32 byType(p: Pair): ZZ32 ...>
      Tests run: 5,  Failures: 2,  Errors: 0

- Echoed: "Expected failure on my first repair: testTypesUnderTwoNames, ClassCastException at the bound". `class ...ArrowType cannot be cast to class ...BaseType`; `Tests run: 5, Failures: 0, Errors: 1`.
- Echoed: "Expected failure on the code before this repair, as on the worker's: testDeclarationsOfOtherApis, 'The return type of under is required'". `AmMany.fss:10:1-23 : The return type of under is required.`; `Tests run: 5, Failures: 1`.
- After the last edit of code, `FORTRESS_THREADS=4 ant testOnly -DtestPattern=ApiMakerJUTest`: `Tests run: 5, Failures: 0, Errors: 0, Skipped: 0`.

## The checker with the written api

The worker parsed what the tool writes; nobody had asked the checker. I took each component of `compiler_tests/` and `library_tests/` that has no api of its own, put its own name into its export clause, let the tool write the api, and ran `fortress typecheck` on it: 1,158 components in one JVM.

    548 taken, 57 not taken, 53 no api written, 494 refused before, 6 with their own name already

- 'Multiple declarations': 0. The rung's goal holds at every one.
- The 57 are older faults of the tool and its printer: 13 a mutable variable's `var`, 7 a variance, 7 `var` on an object's parameter, 5 an `import java`, 10 a form that the parser refuses, 15 others. The first four kinds were also seen by a small program each. Rows NEW-F-5, NEW-F-6 and NEW-F-7, beside the worker's NEW-F-4; NEW-F-8, a tuple's parentheses, is from my own programs. All four also with the base's tool.
- The last code gives the same answer for each of the 1,158 as the worker's.

The tool over the worker's 2,951 components, the worker's code against the last: 2,439 apis written by both. Three differ in the break of an import, and one refused component, `Compiled5.bk`, is asked for fewer types. The parser refuses 78 of the 2,439, where it refused 79. I did not look into nine of the 78, whose cause is neither an operator nor `var`: among them `one_library_tests/Pattern1` to `Pattern3`, `ThrowTest1`, `ThrowTest2a` and `compiler_tests/Compiled5.ao`.

Also tried, and right: static parameters with bounds, sizes and a `where` clause; `()`, a tuple and a varargs parameter as an arrow variable's domain; a tuple of variables of which another api declares one; fields and getters named as a variable elsewhere; operators infix, prefix and with static parameters; an exported api with a syntax error, which the message names; a component's own name inside a whole that it exports; a cover, `f(x: Any)` for two declarations of the other api.

## Step 2

- `XXXJavaImportOwnClassType` failed on the base's class for the right reason, and passes: its key holds type, method and class. A constructor, a private method and an array type never reach the message (`visitMethod`).
- `XXXJavaImportBesideOtherPackage` states today's refusal and takes no side. The open question is on record (`CLIMB-BATCH-38.md:621`).
- On the last build, with `NativeHelperPrivateUnmappedCompiled` and the new `XXXApiContractApplied`, `junit.sh`: 'Saw expected failure' three times, `OK (5 tests)`.

## Step 3

`VarargsBesideGenericOneParameter` asserts the probe's five calls and one more. My own calls beside them, compiled, at one thread: `f(a, a, a)`, `f(3)`, `f(3, 4)` and `f(t)` for a pair `t` run the varargs declaration, as they should. `f(x, x)` for two `x: Any` that hold a `ZZ32` runs the generic one, which is wrong by the run-time types. It is no case of varargs: `m(x: Any)` beside `m(x: ZZ32, y: ZZ32)` answers the same, and R-1310 holds it, 'a compiled call never runs a more specific declaration of another number of parameters'. So R-1506 closes on its own claim, whose calls have arguments of type `ZZ32`.

The same pair as an object's methods dies: `O.m("s")` for `m[\T\](x: T)` beside `m(xs: ZZ32...)`, 'VerifyError: Operand stack underflow', on the base too, while walk runs it. Not R-1506's case, whose claim is of functions. Row NEW-F-10 and the pair `one_library_tests/XXXOneLibraryVarargsMethodBesideGeneric`.

## Step 4

The six lines stand in the list's order, once each, under `one`; the worker's driver run says `PASS 6`. `FileWriteStreamParallelWalk` is parallel and writes files, so I ran it compiled eight times at four threads: exit 0 each time, no `fail`.

## The questions

- **Is it right?** With the repairs above. No other wrong api and no wrong message was found.
- **Did the test come first?** The transcript shows it for step 1 (the echo at 20:34:52, the red run in `junit-red.txt`, the green one after the last edit) and for step 2 (red on the base's class at 21:03, green after). Steps 3 and 4 guard what held.
- **Does each test say what the specification says?** `ApiMakerJUTest` has the checker take each valid component. The two refusals of step 2 rest on no text, as their rows say, `silent`. The varargs test follows `overloading.tex`, "Applicability for Functionals with Varargs and Keyword Parameters".
- **Where it belongs, and complete?** The comparison is the export check's own `equalTypes`. The reading of names before it is the tool's (`OneName`): the checker's expander of aliases needs bound names, and the tool only parses.
- **Smallest, and no slowdown?** The tool goes once over the component and once over each other exported api: 2,951 components in 34 s, one JVM.
- **Has a loud failure become quiet?** No. Two became an answer: a component with a type alias, and an untyped function that another api declares. One answer became an error, a component that exports an api without a source, which the worker argues and the text allows.
- **Is the record true?** Corrected: the report and the lines for the record said that only types are imported and that types are compared as written; Appendix I's new sentence likewise. The counts of Appendix I add up, 67, 24 and 32 of 123. The rows, the worker's four and my six, pass `ledger.py check --rows` but for the placeholder's number. The spec's build is the worker's; my change of one sentence uses no macro.
- **Points to report:** none of the rung's. Beyond the section: `tools/FortressAstToConcrete.java`, `forImportNamesOnly`, which `fortress unparse` also uses.

No count of the checker and no distance belongs to this rung: it edits neither the checker nor the code generator.
