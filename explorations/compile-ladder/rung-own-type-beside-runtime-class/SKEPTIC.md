# Skeptic's report: rung M, a program's own type beside a run-time class

Judged: `f86d72ed6d`, on 04d3f8648b. Verdict: **approved**, with two repairs. Nothing is contested, and no point to report of the rung's list is reached.

## Finding 1: a name twice in one list was accepted

`declareWhereVariables` compared a `where` clause's variables with the names around the declaration and not with each other. So `f6(x: ZZ32): ZZ32 where [\nat gg, nat gg\] = x` got no message, and `where { type Both2 = ZZ32, type Both2 = String }` loaded and printed `accepted`. Two static parameters of one list are the same fault at the same method; R-852 holds them. `Specification/basic/declarations.tex:426-431` settles all three.

Repaired in `7f42089d40`: `TypeDisambiguator.refuseDeclaredInReach` also reads the earlier names of the list, one set and one condition. No tracked `.fss` or `.fsi` declares such a list but R-852's own program (a scan of every static parameter list and `where` clause).

The test, `tests/TypeAliasDeclaredTwiceRefused` with four more cases, by `harness-one.sh` on the worker's build:

    Expected failure: walk refuses TypeAliasDeclaredTwiceRefused with the twelve messages of the worker's code and 'Type ODOT is already declared', and without 'Type Twin', 'Type half' and 'Type Alias is already declared', so its key is unmet and the test is red
     Refused at load, but did not satisfy load_exception_matches; expected
    Tests run: 1,  Failures: 1,  Errors: 0

After the repair: `OK Saw expected refusal at load`; `FORTRESS_LIBRARY=one bin/fortress compile` gives the sixteen messages. The fourth case, a method's operator parameter named as its object's, already held on the base: it is R-1570, a crash when it was found, refused since `d71d781371`, and no test held it.

R-852 keeps its other half, two value parameters of one name, now with an expected failure, `tests/XXXTwoParametersOfOneNameRefused` ('Saw expected failure: loaded and ran, not refused at load').

## Finding 2: an own type's coercions were refused beside those of the library's type that the import leaves out

The worker recorded it as NEW-M-1 with an expected failure. The cause is one condition: a coercion is a function named after its type, and `OverloadingChecker.importsOnDemand` asked whether the `except` clause lists the function's name, not the type's. `Specification/basic/components/source-code.tex:234-250` leaves the type out, and its coercions are part of its declaration. With the condition, the program compiles and runs, so it is a repair as small as the section allows for `Boolean`.

Repaired in `81bc7ff06b`. The test is `compiler_tests/OwnTypeCoercionBesideLibrarys`, now plain, with coercions from a `ZZ32`, a `String` and a numeral. By `junit.sh` on the worker's build:

    Expected failure: the link of OwnTypeCoercionBesideLibrarys reports 'There are multiple declarations of coerce ZZ64 with the same parameter type: ZZ32', so the link test and its run test are red
        There are multiple declarations of coerce✎ZZ64 with the same parameter type: ZZ32
    File OwnTypeCoercionBesideLibrarys.fss has 6 errors.
    Tests run: 2,  Failures: 2,  Errors: 0

After it: `OK (2 tests)`. The same on the one library (`SH1`, below), and with the type and its coercion in an api, imported on demand and by name (`SH2`, `SH3`: 6, 7). The library's coercions of types that the import keeps still run (`SH4`: 6, 4.0).

## Finding 3: walk takes an imported type for the library's

An own `trait Boolean` in an api of the program, with the library's left out of the import: walk stops at load, 'Attempt to extend object type Boolean, saw Local@0/0', on the base too, and an import of the trait by name never starts, as R-1692's operator. Compiled, both run on this tree. The rung does not touch walk. Recorded as NEW-M-3 with `tests/XXXImportedTypeNamedAsLibrarysWalk` (`b730ccba49`; 'OK Saw expected exception'; with the trait under a free name the program runs clean).

## Finding 4: sentences of the record

- R-1495's new line said `Boolean` alone dies on both libraries. On the prelude, with the library's left out, an own `Character` died too: 'NoSuchMethodError: ...FCharacter SF1.Character(...FZZ32)'; and an own `NN64` was refused as a value. The line and the fact say so now.
- R-1592's line, F-611 and the revival change take finding 1, R-852 gets a new line, NEW-M-1 leaves the list, and R-1570 closes. The five lines pass `ledger.py check --rows` but for the numbers that two of them await.
- A program's component named `FlatString` with an object `FlatString` as a static argument dies compiled on the prelude, VerifyError, old code and new: the run time's own table holds the one library's rows under either library (`runtimeSystem/Naming.java:371`). A note for R-878, the same component under walk.

## What I attacked

Each program under walk and compiled, on the rung's build and on the old code, unless said. "Old" is the base's compiled run.

| Program | What it holds | The rung, both paths | Old |
|---|---|---|---|
| SA1 | own generic `Character[\T\]`, `ZZ32Vector[\T\]`, `StringVector[\T, nat n\]`, `FlatString[\nat n\]` | a 6 3 s 5 s end | VerifyError, `FZZ32Vector` |
| SA2 | own `Character`, `JavaString`, `FlatString` as exceptions, thrown and caught | char 9, java 8, flat, none | NoSuchMethodError, `FCharacter` |
| SA3 | functional methods, operators, `=`, `===`, varargs, `Just`, a coercion from own `Character` to another own type, a `comprises` trait `JavaString` | 7 12 7 8 7 7 3 true true 8 7 | 'FlatString is a type of many values' |
| SF1, SF2 | the library's `Boolean`, `Character` or `Char` and `ZZ64`, by their values, beside own types of the names, in a `typecase`, in `Box`, through a generic; SF1 on the prelude, compiled alone | else,own char,own bool,else,else,own long and so on | NoSuchMethodError |
| SD3 | an api with own `Boolean`, `JavaString`, `Character`, a pair, an arrow and a variable of them, used by another component | compiled right; walk is finding 3 | not run |
| SD4 | `import java` of helpers that answer the library's `Boolean`, beside an own one; compiled alone | less 7 'not less' 3 | NoSuchMethodError, `FBoolean` |
| SG1 | overloaded functions that answer own types, arrows, pairs, an inferred static argument | 3 a 4 b 5 6 7 13 7 6 | not run |
| SH1 | the coercions of own `ZZ64` and `RR64[\T\]`, one library | 6 14 8 15 str 4.0 5000000001 | not run |
| SF3 | an own `Boolean` as an `if`'s condition | refused, as before | the same |
| SB1 | eleven pairs of one name in one reach: a trait's, object's, function's and method's clause against methods, a local function, an object expression, the trait's own name, a clause's alias, `bool` | eleven refusals on the worker's code, 'Type aa is already declared.' and so on | walk, the only old run: none of them, and a later failure at the trait's own name |
| SB2 | valid neighbours: one name in reaches that do not overlap, a method of the variable's name, variables named `Maybe` and `List`, which an on-demand import offers | 42 43 155 47 4 3 5 | the same |
| SB3, SB4 | the same pairs in an api | refused at the api | not run |

No shared state is touched, so I ran no second thread count.

## The questions

- **Is it right?** Yes. A type's api decides, and the lookup under the compiled component is what `jvmTypeDesc` does for every other type. After my repairs, `jarcmp.py` against the base build: one library 'jars 35, entries 3499, classes 2340, jars differing 0', prelude 'jars 24, entries 602, classes 495, jars differing 0'.
- **Did the test come first?** Yes, by the transcript: `old1`, `old2` and the walk test at 04:43 to 04:48, each with its `Expected failure:` line, the code applied at 04:48:51. The announced NoSuchMethodError came as a refusal at the link, and the report says so.
- **Do the tests say what the specification says?** Yes. No valid program is refused that I found.
- **Complete?** With findings 1 and 2. `BuiltinPrimitiveRewriter.java:192-204` still reads a declared type's bare name, a known expected failure (`XXXNativeHelperOwnCharCompiled`).
- **The part that is left out.** The worker's reason holds: the trial shows the three team tests red (`XXX7h`, `XXX9c`, `XXX9d`), since an error of the type pass keeps the unit from the expression pass. The section allows the move only without a change of behaviour.
- **Smallest?** Yes. A quiet value in place of a loud failure: none.
- **The count stage,** once on each tree at the worker's commit, one after the other, under load 13 to 17: base 1m57s (user 137 s), rung 2m47s (user 154 s), each `#total 0`, `#locations 0`, `#crash none`; the tables are equal, and so are the two `run.txt` files after each tree's path is replaced. After my repairs I ran it no more: the tables are those of the worker's commit.

## The runs after the repairs

The tests whose programs hold a `where` or an `except` clause, or that pin 'already declared', and the rung's own:

    compiler_tests OK (111 tests); parser_tests OK (3 tests); one_library_tests OK (34 tests); tests OK (66 tests)

## For the gather

- `OverloadingChecker.scala` changes at `importsOnDemand`, away from F's and W's places; `git merge-tree` finds no conflict with either branch, and with G's only the known one in `CodeGen.java`.
- The programs that the batch's record names for M: MeetOwnTypesAndRest and OwnNameAndZero.
