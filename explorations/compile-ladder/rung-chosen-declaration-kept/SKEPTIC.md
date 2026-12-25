<!-- The skeptic's report on rung E of climb batch 46, the checked tree's chosen declaration and Entry.of: one fault of the change found and mended (a name passed at an arrow type was refused), four corrections of its record, two expected failures added; programs of functions as values, of tuples at a dispatch, of imported methods, field reads and type assumptions against walk and the old code. -->

# The skeptic on rung E, `rung-chosen-declaration-kept`

Judged: `b6ff52f0d6`. The branch holds the patch `66e152e8aa` whole and four expected failures of the worker's. Lines are those of the head after my commits.

**Verdict: approved.** The change does what its section says. It had one fault, which refused programs that ran before. I mended it. Nothing is contested.

## 1. The fault of the change

`CodeGen.overloadedValue` (`compiler/codegen/CodeGen.java:5006`) goes through the numbers of arguments of a name's declarations in rising order. It refused at the first number at which no declaration is less specific than each other one, also where a parameter of an arrow type takes a declaration of a larger number. So a program that ran on the base was refused:

    fm(self): String, fm(x: String): String, fm(self, x: Any): String
    app2(f: (Sh, Any) -> String, s: Sh): String = f(s, 1)
    app2(fm, Ci)

| Code | Answer |
|---|---|
| base, walk | `Sh Any` |
| the worker's | "Can't compile this reference to an overloaded function yet: no parameter of an arrow type receives it, and no declaration of 1 parameters is less specific than each other one" |
| `8a16541e68` | `Sh Any` |

The mend passes over the numbers of arguments that the taken declaration does not have. Test: `compiler_tests/OverloadedFnValueArities`, the name `kk`: "Tests run: 2, Failures: 2" with that message on the worker's code, `OK (2 tests)` after. Then the 110 `.test` files of `compiler_tests` and the 46 of `one_library_tests` whose names speak of function values, overloading, dispatch, references and covers: `OK (183 tests)` and `OK (72 tests)`. The stack's last commit, `3442966af2`, has the same loop. My commits merge with it without a conflict (`git merge-tree`).

What settles it: `basic/functions.tex`, "Function Applications", an overloaded function has each declaration's arrow type.

## 2. What I ran

Each program ran compiled on this tree and on the base build, and under walk, unless a line says otherwise. "Same" means the same lines as walk's.

| Programs | This tree | The base |
|---|---|---|
| A name of six declarations of 0 to 3 arguments: bound, called, passed at eight arrow types, held in a field and at `Any`, returned, in a `typecase` | same, 27 lines | refused |
| Functional methods beside functions as a value; written `nat` arguments; a constructor beside a function of its name, own and imported, plain and generic; Java functions | same | refused, or `Unable to read serialized data` |
| Names of three components, with declarations that the api does not show | same, but for R-1257 | refused |
| **Random names**, `evidence/random-values.py`, seeds 1 to 8: 320 names, 2,194 calls through values, half of the programs over two components. The expected declaration is computed by the rules | no `DIFF` line | not run |
| **Random tuples**, `evidence/random-tuples.py`, seeds 1 to 4: 160 names, 782 calls of generic functions and methods at tuples made at wider types | no `DIFF` line | not run |
| Tuples at a dispatch, by hand: nested, with an arrow, `Any`, `()`, a generic object, three elements | same | `NoSuchFieldError … RTTI RTTI` |
| Methods that two or three imported traits hand down, generic and plain, at types of the program and of the api, with a type of the program that has the name of one of the api that is not imported: 33 calls | same | dies at the 22nd, R-594 |
| Generic methods overloaded over two imported traits, a chain of them, an object with static parameters: 25 calls | same, but for one line, R-1464 | `ClassCastException` at the 5th |
| Getters, setters, compound assignments, parenthesised reads, subscripts, bare method names, on imported and generic traits | same | same |
| Receivers of a type parameter with a `where` clause: a field, a setter, a getter, plain and generic methods, `X` bound by the clause, the type parameter of an object | same | same |
| Type assumptions of generic, imported and inherited traits, and of an object | same | "Can't find the body that …" |
| Generic declarations that their bounds alone tell apart, as calls, values and methods | same, but for R-1257 | `Unable to read serialized data` |

Fifteen of these ran under the one library too, with the same lines, and sixteen at `FORTRESS_THREADS=4`. Three were compiled again from the trees in the caches, so the declaration in a field read and in a dotted call comes back as it was written.

The class check over the caches folder with my programs in it showed what no run had reached: an object with static parameters below a plain trait (section 4, 1), and `evidence/FunctionalSelfPlaces.fss` (section 5).

## 3. The questions

- **Is it right?** Yes, with the mend. Where the two paths differ, the cause is a row: R-1257, R-1310, R-1437 (the nested form that the worker adds), R-1464, R-559, R-1708.
- **Did the test come first?** Yes. The worker's transcript has "Expected failure: each of the 13 tests of compiler_tests is red on the base build: …" in the command of the first run, before the patch's code was put on: "Tests run: 29,  Failures: 18". After the last edit, `OK (31 tests)`.
- **Does each test say what the specification says?** Yes. Walk agrees with each new one. `CrossComponentDispatchValue` and `GenericTupleElementDispatch` rest on the two passages that the report quotes, which are where it says.
- **Is it complete?** Function values, calls, arms and writers ask the entry. What does not yet is in the probe's report, section 5.2, and the section leaves it alone.
- **Is it the smallest change?** A patch that was tried whole. A comment in `OverloadSet` ("these will be non-null after "split"") speaks of two fields that are gone. I left it: a later piece edits around it.
- **Has a loud failure become a quiet value?** No. The other way round once: `f = pair` for `pair(p: (ZZ32, ZZ32))` beside `pair(x: Any, y: Any)` ran the wrong declaration for `f(1, 2)` on the base, and is refused now. Some refusals became failures at run time, all loud, by R-559 and R-1708.
- **The checker.** The change adds to each candidate of a dotted call the name of its declaration, which each index entry keeps once made. No work grows with the declarations of a name. The count and the distance are those of the plan's gate.
- **Is the record true?** Not whole: section 4.

**A guard of the team's that the worker's table does not name.** `OverloadSet` left out a generic dispatch class whose schema is its parent's ("temporary fix … see bug PROJECTFORTRESS-19"). The idea lives on in `takeItsName`: a scope lists one set for each template's name, and the parent is listed last. Its case, two generic declarations whose parameters share a name and differ in their bounds, dies on both trees by R-1212.

## 4. Corrections of the record, `5306fe15e3`

1. **R-1696 is not closed for each plain trait.** Where an object with static parameters overloads a generic method of a trait without any, a call that must run the inherited one dies: `NoSuchMethodError: … ArA$Plain$RTTIi.\=ArA\%Plain__1()`. That is R-1354's cause, and its line says so now. Rung M's tree runs the program.
2. **F-473 named two refusals of a value.** There is a third, a declaration of a tuple beside one of its elements. It had no test: `compiler_tests/XXXOverloadedFnValueTupleBesideElements`, `OK Saw expected exception`, and red with the tuple's declaration taken out. R-1310 has it.
3. **R-1257** is wider: `g[\A\](c)` runs `g[\U extends C\]` beside `g[\T extends A\]`, on the base too, as a call and as a value.
4. **Points to report**: the program that ran and is refused, and the refusals that are failures at run time now, were not in the report's list.

## 5. Found, on the base too

- **A block of more than about 175 local variables crashes both paths**, `StringIndexOutOfBoundsException` in `Printer.indent`. `NEW-E-3`, `tests/XXXManyLocalVariables`: an expected failure as it is, red with a hundred variables. Not mended: it is the writer of every cached tree, and nothing of this rung.
- **An object that declares a functional method of a name of which its trait has two, one with self first and one with self second**, dies when its class loads: `StackOverflowError` on the base, `VerifyError` here. Rung M's tree prints PASS, so it needs a row only if M does not land.

## 6. For the gather

On the merged tree, with the setup lines of the skill:

- `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh E ProjectFortress/compiler_tests OverloadedFnValueArities.test XXXOverloadedFnValueTupleBesideElements.test` must be OK.
- `evidence/DeclaredArrowValue.fss`, linked and run, must print PASS. It needs rung A's reading of a variable's declared type and my mend together: A's tree alone refuses it, and so does this one.
- `evidence/FunctionalSelfPlaces.fss`, linked and run, must print PASS, by rung M.
