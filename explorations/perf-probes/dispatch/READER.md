<!-- The reading of the probe dispatch: what its maker could not see, with the program and the output for each finding, the repairs on wip/read-dispatch with their tests, what stays open, and the verdict. Read at 1faa72284a and at the later commits up to 2b4a9e06d7, 31 December 2026. -->

# The probe `dispatch`, read

**Verdict: ready with my commits.** Take `wip/read-dispatch`, which holds `probe/dispatch` up to `2b4a9e06d7`. Without them six kinds of call die, or run a wrong declaration or a wrong instance.

The report and `record.md` were not there yet, so I have not held them against the code.

## Repaired

Each test was seen to fail first, in the way that its commit says.

| | what went wrong | seen | repair | test |
|---|---|---|---|---|
| 1 | A generic declaration of one parameter, beside a generic one of another number of parameters, at a value of the type `Any`: the arm wrote its static argument over the list of the values. | `VerifyError: Bad type on operand stack in arraylength` | `6cad1c8ea9` | `PairAtAnyTwoParameters` (`76df363955`) |
| 2 | A type parameter with two unrelated bounds, `both[\T extends {A, B}\](x: T, y: T)` beside `both(x: Any, y: Any)`: the less specific declaration ran, **silently**. One that no value names ran at the type of `()` (`5692e80f02`, as before the branch), so its `Box[\T\]` was of a wrong type, silently too. | `FAIL: any =/= both` | `37b08d9ab8` | `XXXIntersectionInstanceInDispatch`, and its Link (`3976ee3505`) |
| 3 | Of an open number of values, `takes[\T extends Shape\](a: ZZ32, fs: (T -> ZZ32)...)`, only the first ones and the last had a say in `T`: a wrong instance, **silently**. | `at Shape =/= at Circle` | `37b08d9ab8` | `OneLibraryVarargsPairChoice` (`c3668182f1`) |
| 4 | A pair or `()` held at `Any`, where the declaration that the call names has a varargs parameter: the less specific declaration ran, **silently**. Without a varargs parameter the probe does it right. | `Any... 1 =/= ZZ32... 1` | `e854bd24c5` | `OneLibraryVarargsOneArgument` (`8d3cb41fb0`) |
| 5 | A varargs parameter of a tuple or arrow type without static parameters, `(ZZ32, String)...`. | `NoSuchFieldError: ... RTTI` | `ede938a173` | `OneLibraryVarargsPairChoice` |
| 6 | The same with a static parameter, `(T -> ZZ32)...` or `(T, String)...`; so the displays `{ k \|-> v }` of two map types imported together. The maps are inferred from the code, not run: `Map` does not compile on the one library. | `Unable to read serialized data for Abstract\=Arrow...` | `ede938a173` | `OneLibraryVarargsPairChoice` |

**What settles 2 and 3** is `basic/overloading.tex`, "Overloading Resolution": a declaration runs "at the instance in which each type parameter is the intersection of the upper bounds placed on it", and is "never instantiated with BottomType". So the arm applies now at the intersection. The compiled path has no descriptor of one (R-559), and an instance that needs it stops with that message, which is loud. An instance that needs none runs. Where the bounds come from values alone and can exclude each other, the arm is passed over as before.

This changes two sentences of the worker's: DESIGN.md, "The dispatch would die there too, loudly", was not true of the code and is now; and the instance `()` of `5692e80f02` is gone, while its test (`none`, in `GenericInstanceBounds`) passes.

## What a batch has to know

- **Close R-1310, but not its note** ("there a varargs parameter reads the pair as one value too"). `reader/RdOneValueAtVarargs.fss`: walk `2 0 1 2`, compiled `1 1 0 1`, as before the probe. The declaration that the call names takes one value of the type `Any` as one element, whatever it holds. The sources disagree: `basic/functions.tex`, "Function Applications", goes by the argument's type, which gives one element. Walk hands over the elements, and so says the design of `takes` ("also when it is held as one value"). It needs a row of its own, and a decision.
- **R-851 closes in part.** `reader/RdArrowAtAny.fss`: `(T, T) -> ZZ32` and `Box[\T\] -> ZZ32` are passed over for a function on `Any` or `Object`. Walk `pair box box`, compiled `any any any`, silently, as before the probe. The specification has walk's answer. I did not mend it: whether a value fixes `T` is decided at compile time in `Arm`, and here only the run tells.
- **R-1212 closes for functions, not for methods.** `reader/RdMethodsOneParameterName.fss`: two generic methods of one trait, both with a parameter `S`: `ZipException: duplicate entry`. Walk: `Shape Object`.
- **R-559** gets a further route, item 2 above, with `XXXIntersectionInstanceInDispatch` as its test.

## Older gaps, not of the probe

The old code does the same in each. I searched the ledger for the words of the messages and for `n = m`, and found no row.

| program | compiled | walk |
|---|---|---|
| `RdArrowsAbove`: two functions alone place bounds on `T`, on `Round` and on `Red`, and a `Ball` is both | `any`, silently; the specification has the generic one | `any` too, near R-591 |
| `RdWrittenAtTraitsMethods`: `op[\Shape\](l, c)`, two generic functional methods of a generic trait | the compile stops, `Number of args does not equal number of parameters in StaticTypeReplacer` | `Failed to find any matching overload` |
| `RdOverloadedArgument`: `app(tag, "s")` for an overloaded `tag` with one generic declaration | the compile stops, `T is not in the kind env` | `any` |
| `RdMethodBoundNamesTraits`: a method's bound is its trait's static parameter, beside another method of the name | the compile stops, `K is not in the kind env` | `Missing type K` |
| `RdReferenceWritten`: `f[\Object\]` as a value, where another `f` takes two static arguments | the compile stops, `FnRef has static arguments that a declaration of its name does not take` | `Object` |
| `RdSizesEqual`: `where { n = m }` of two sizes, one declaration | `square` for a 3 by 4 matrix, silently; among several declarations the probe refuses it | `square` |

A function on `Any` at a parameter `(ZZ32, ZZ32) -> ZZ32` dies as R-1708 says, also when a dispatch finds the declaration.

Walk alone is wrong, and the compiled path right, at `opk[\opr ODOT\](x: OpBox[\ODOT\])` (R-1367), at two unrelated bounds (R-591), and at a generic dotted method that a trait's instance gives, `look[\T\](x: Two[\K, T\])` in `Holder[\K\]` beside `look(x: Any)`: walk answers `any`, compiled `two`. I did not look for a row of the last.

## What I attacked

About fifty programs, each run by walk and compiled with the one library, and held against the specification where the two differ. No difference beyond those above:

- calls inside generic functions, generic traits and their objects, across a component and an api, through a function passed as a value;
- dotted, functional and operator methods, inherited and overridden, with varargs among them;
- tuples, `()`, varargs of up to three declarations with different numbers of plain parameters, constructors beside functions of their name;
- written static arguments, sizes, booleans, operators, `where` clauses;
- arrow types as parameters, nested ones too;
- comprehensions of mixed types, for `CVReduction`;
- `atomic` and parallel loops at one and at four threads: 6000 dispatches in a `SUM`, in a `for` with an `atomic` update and inside `atomic`, each with the sum expected.

**Order.** `OverloadingOracle.before` can go round in no cycle among valid declarations, by reasoning: at the smallest number of values that decides a pair, one of its places is strictly narrower, and each comparison at a greater number includes that place.

**Cost.** I compared bytecode, and timed nothing. From the old code to `1faa72284a`, MicroGptFlatQuick, MicroGpt and ArrayAlgebra differ only in names. Of the methods of FortressLibrary, 14528 are the same and 360 differ, mostly in names or by fewer tests. More tests stand only in the generic arms of `+ - MIN MAX = CMP NE`, for bounds that name the parameter itself, and one each in `array1`, `array2`, `array3` and `print`. The path of a scalar `+` in a `SUM` is unchanged. My repairs change no method of FortressLibrary (14833 the same, 0 differ), of MicroGptFlatQuick or of MicroGptAplQuick.

## What ran

On the merge with `47a648910b`: 218 tests of `compiler_tests` (each test that the branch touches, and the families of overloaded values, instances, `where`, overrides) and 104 of `one_library_tests` (varargs, components, overloads, comprehensions), all passed. The three quick checks of microGPT passed 3 of 3. On the merge with `2b4a9e06d7`: the tests of the table, `OneLibraryVarargsBelowInheritedPair`, `VarFieldAssignedSubtypeRun`, `StaticChoiceJUTest`, `SignatureJUTest` and `RunTimeAloneJUTest`, all passed.

**Not checked:** the claim of equal class files for the first move, which needs a build of its own; the worker's report and `record.md`; no whole suite, and no walk suite.
