# Rung M: a program's own type beside a run-time class, and a name declared twice in one reach

Climb batch 44b, rung M, on 04d3f8648b. Rows 1495 and 1592 close. Two steps landed, one part of step 2 is left out with its reason ("The part that is left out").

## 1. A program's own type that has the name of a run-time class

**Wrong.** `NamingCzar`'s two tables of special types, the types whose values a run-time class carries (`FCharacter`, `FBoolean`, `FZZ32Vector`), held each row twice: under the type's name with its api, and under the bare name (`compiler/NamingCzar.java:579-582` at the base). A component's own type has no api in its name in the syntax tree. So a program's own `Character` matched the library's row, its descriptors named `FCharacter`, and the run died. The checker asked `payloadObjectClass` in the same way (`scala_src/typechecker/impls/Misc.scala:682`) and refused a program's own `object FlatString` as a value: 'FlatString is a type of many values, not a value.'

**Changed.** The patch of the trial, `explorations/perf-probes/batch-44-trials/patches/M1-2-code.patch`, as it stands:

- A row stands under its api's name alone (`NamingCzar.b`, `compiler/NamingCzar.java:579`).
- A type whose name gives no api is looked up under the component that is compiled (`byDeclaringApi`, `:588`; `payloadObjectRow`, `:692`). `fortressTypeIsSpecial` and `payloadObjectClass` take that component. `CodeGen` gives `thisApi()` at five calls, and the checker its own unit's name.

No name decides anything here: the api of the type does (P-190). It is the way that `jvmTypeDesc` already took for every other type of the component, `id.getApiName().unwrap(ifNone)`.

**The specification.** Nothing reserves these names. `Specification/basic/components/source-code.tex:234-250` gives the `except` clause that leaves a library's name out of an import, and a name is imported on demand only where the component declares it nowhere.

**`trait Boolean` had the same cause.** Its row goes into the table by the same method, so the same line cures it, on both libraries.

**The tests, first on the old code.**

    echo "Expected failure: the link of OwnTraitBoolean passes, and its run dies with a VerifyError before any line, so the run test is red: no 'no' on the output"
    ONE_JVM=1 .../merged-tests/junit.sh old1 ProjectFortress/compiler_tests OwnTraitBoolean.test
    . link ProjectFortress/compiler_tests/OwnTraitBoolean  OK (time = 7006ms)
    Exception in thread "main" java.lang.VerifyError: Bad type on operand stack
        Type 'OwnTraitBoolean$Yes' (current frame, stack[1]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FBoolean'
    Tests run: 2,  Failures: 1,  Errors: 0

    echo "Expected failure: the links pass; the run of OneLibraryRunOwnTypeNames dies with NoSuchMethodError and the run of OneLibraryRunOwnTraitBoolean with a VerifyError, so both run tests are red"
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh old2 ProjectFortress/one_library_tests OneLibraryRunOwnTypeNames.test OneLibraryRunOwnTraitBoolean.test
    OneLibraryRunOwnTypeNames.fss:32:7-15:
        FlatString is a type of many values, not a value.
        Type 'OneLibraryRunOwnTraitBoolean$Yes' (current frame, stack[2]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FBoolean'
    Tests run: 4,  Failures: 3,  Errors: 0

`OneLibraryRunOwnTypeNames` failed at its link, not at its run, since the checker's half of the defect comes first. The same program without `object FlatString`, through the same harness on the old code, links and dies at its run:

    echo "Expected failure: without the object FlatString, which the checker refuses first, the link passes and the run dies with NoSuchMethodError"
        Type 'com/sun/fortress/compiler/runtimeValues/FStringVector' (current frame, stack[1]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32Vector'
    Tests run: 2,  Failures: 1,  Errors: 0

It is a VerifyError, not the NoSuchMethodError of the row, because this program hands an own object to a parameter of an own trait, which the verifier checks before any call is linked. The row's own program, `CgCharacterName.fss`, holds one type and gives the NoSuchMethodError.

**The passing run,** on the final build:

    ONE_JVM=1 .../junit.sh xxx ProjectFortress/compiler_tests XXXOwnTypeCoercionBesideLibrarys.test OwnTraitBoolean.test
    OK (3 tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh final2 ProjectFortress/one_library_tests OneLibraryRunOwnTypeNames.test OneLibraryRunOwnTraitBoolean.test
    OK (4 tests)

`bin/fortress` runs both programs of `one_library_tests/` too: `PASS`, and `no` as the last line.

**No type of the library lost its class.** After `ant compileAll` and `library-build.sh` on the final code:

    python3 -I explorations/coordinator/tools/byte-oracle/jarcmp.py <base>/default_repository/caches-one default_repository/caches-one
    TOTAL jars 35, entries 3499, classes 2340, jars differing 0
    ... caches
    TOTAL jars 24, entries 602, classes 495, jars differing 0

**Beyond the tests,** each compiled and run once: `CgCharacterName` and `CgFlatStringName` (`mine`, `130`); the team's `Compiled6.u`, whose own `trait Boolean` no run test has, prints `6765`; own types `Character`, `ZZ32Vector` and `StringVector` that an api exports and another component uses; own `ZZ64`, `ZZ`, `RR32`, `NN64` and `Character` (or `Char`), with the library's left out, on both libraries; own types of these names in overloads, in a `typecase`, as static arguments, in a mutable variable that a closure reads; own `NN8`, `JavaString` and `FlatString` with a coercion from a numeral.

## 2. A name declared twice in one reach

**Wrong.** `TypeDisambiguator` put the type variables of a trait's `where` clause among the names of their reach, and no other variable of a `where` clause. So these ran on both paths:

- `m[\nat q\](x: Bytes[\q\])` in `trait AnyW comprises { W[\q\] } where [\nat q\]` (the row's case);
- `trait X[\nat q\] comprises { W[\q\] } where [\nat q\]`;
- `f[\nat n\](x: X[\n\]): ZZ32 where [\nat n\]`, `f[\T\](x: T): ZZ32 where [\T\]`, and an object's clause so.

Each form, in a program of its own, prints its value on the base, under walk and compiled (`old-fortress.sh <base> <caches> P.fss`, then `compile` and `run`: 42, 4, 3 and 4). The section names the first. The others are the same fault at the same place, and the text settles them alike, so they are refused too.

**The specification.** `Specification/basic/declarations.tex:426-431`: "It is also a static error for multiple declarations with overlapping reaches to declare the same name in the same namespace unless the declarations are \emph{overloaded} or one declaration \emph{shadows} the other". `:320-322`: "Static-parameter declarations and hidden-type-variable declarations are also collectively called \emph{static-variable declarations}." `:373-374`: "all the static-variable declarations declare names in the type namespace". `Specification/basic/trait-parameters.tex:381-384`: "A \KWD{where} clause may introduce new static variables, i.e., identifiers for types and other static entities that may not be static parameters."

**Changed.** `TypeDisambiguator.declareWhereVariables` (`compiler/disambiguator/TypeDisambiguator.java:177`) reads the variables of a `where` clause, of every kind, of a trait, an object and a function or method. It refuses each that is declared in its reach, by `refuseDeclaredInReach`, and holds their names in `_declared` against the declarations inside. `extend` is split, so that a trait's type variables still enter the type environment as before (`withParams`).

**The test, first on the old code.**

    echo "Expected failure: walk refuses TypeAliasDeclaredTwiceRefused with the seven messages of before and without 'Type bits', 'Type width', 'Type depth', 'Type height' and 'Type Item is already declared', so its key is unmet and the test is red"
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.fss ProjectFortress/tests/TypeAliasDeclaredTwiceRefused.test
     Refused at load, but did not satisfy load_exception_matches; expected
    Tests run: 1,  Failures: 1,  Errors: 0

After the change, in the run of 51 tests below:

    . interpret .../TypeAliasDeclaredTwiceRefused  OK Saw expected refusal at load

The program is on step 7's list under the one library. `FORTRESS_LIBRARY=one bin/fortress compile` gives the twelve messages, and they match the test's key.

**No program is hit.** Every tracked `.fss` and `.fsi` with a `where [` was listed; both libraries compile, and the tests that hold a `where` clause pass (below). No model line changed.

## The part that is left out

The section moves the refusal of two traits or objects of one name from `ExprDisambiguator.checkForShadowingType` into `TypeDisambiguator.declareTypes`, "with no change of behaviour". The move changes behaviour. An error of the type pass keeps the unit from the expression pass (`compiler/Disambiguator.java`, `if (newErrs.isEmpty()) new_comps.add(tdResult)`), and the team's `XXX7h`, `XXX9c` and `XXX9d` pin the errors of the expression pass beside these. Tried in a scratch copy of the class, put before the build's:

    java ... -cp <scratch classes>:<class path> com.sun.fortress.Shell junit compiler_tests/XXX7h.test compiler_tests/XXX9c.test compiler_tests/XXX9d.test
    File Compiled9.c.fss has 6 errors.          (the test pins 38)
    File Compiled9.d.fsi has 1 error.           (the test pins 3)
    Tests run: 3,  Failures: 3,  Errors: 0

To keep the behaviour, the type pass would hand a second list of errors to its caller, which would add it to the expression pass's errors, for components and for apis: more code than the seven lines that it replaces. So the check stays where the team put it, and the comment of `declareTypes` says why (`TypeDisambiguator.java:129-132`).

## Tests of the mechanism, on the final build

The compiled tests whose program names `Character`, `JavaString`, `ZZ32Vector`, `StringVector` or `FlatString`, has an `except` or a `where` clause, or pins 'already declared', each folder's list in one JVM by `junit.sh`, and the walk tests with a `where` clause or a type declared twice by `harness-one.sh`:

    compiler_tests OK (208 tests); library_tests OK (38 tests); other_compiler_tests OK (30 tests); parser_tests OK (3 tests); one_library_tests OK (48 tests); tests OK (51 tests)
    ant testOnly -DtestPattern=NamingCzarJUTest: Tests run: 3, Failures: 0; NeighbourCompilesJUTest: Tests run: 14, Failures: 0

`XXXNativeHelperOwnCharCompiled` stays an expected failure: another table reads the bare name `Char` there.

**The checker's speed.** The count stage once on each tree, one right after the other, on a machine that other agents loaded (4 CPUs, Intel Xeon at 2.10 GHz, booted 2026-12-23 14:38:23, load 17 at the start and 15 between, JDK 25):

    base    real 2m26.986s  user 2m27.157s   #total 0  #locations 0  #crash none
    change  real 2m19.312s  user 2m26.026s   #total 0  #locations 0  #crash none

The tables are equal, and the two `run.txt` files are equal after each tree's path is replaced. There is nothing to make faster. Three programs with own types compiled with `-Dfortress.analyzer.answers.cache=false` give the same output.

## Decisions

1. **A type without an api in its name is one of the compiled component.** Not taken: an own type marked where it is made, and a list of names; the first is a second record of what the api says, the second is against P-190.
2. **The refusal reaches every variable of a `where` clause,** of traits, objects and functions. Not taken: the size variables of a trait's clause alone, which leaves `f[\nat n\](...) where [\nat n\]` accepted against the same sentences.
3. **The names go into `_declared`, not into the type environment.** In the environment, a size variable written as a type, `m(x: q)`, would be answered as a type variable, and the clear refusal of today, 'q is undefined.', would be lost: that is what a size parameter gets (NEW-M-2).
4. **The move of `checkForShadowingType` is not made** (above).

## Defects found

- **NEW-M-1:** the checker refuses a program's own type that has the name of a library's type, left out of the import, where both declare a coercion from one type. `compiler_tests/XXXOwnTypeCoercionBesideLibrarys`. Its first run: 'Saw expected failure'; with a coercion from `Boolean` in its place, one run, the program compiles and the test is red, 'Saw wrong failure. compile'. It is the first `XXX` test of this rung. Mended since (`SKEPTIC.md`, "Finding 2"): the test is now the plain `compiler_tests/OwnTypeCoercionBesideLibrarys`.
- **NEW-M-2:** a size parameter written where a type stands is accepted, or stops the compiler with a ClassCastException. `tests/XXXSizeParameterAsTypeRefused`, 'Saw expected failure: loaded and ran, not refused at load'.

## Points to report

None reached: no class file of the one library changed.

## Sentences of the specification made false

None. `grep -rn '~1495\|~1592' Specification --include=*.tex` prints nothing, and no box of the chapters on declarations, imports or static parameters says what either path did here.
