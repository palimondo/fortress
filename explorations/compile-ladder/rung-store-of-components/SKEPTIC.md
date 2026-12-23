# Skeptic: the store of components

Verdict: **approved**, with four repairs of mine. The head that I judged is `13325741a0`. The first nine commits after the first test are the nine patches and nothing else: the patches applied by themselves on `5f8704a944` give the tree of `57cfe105df`, file for file. After them the worker made three small changes, each named in the report.

## What I found and mended

| what was wrong | commit | the test |
|---|---|---|
| **A refused link took the last good program away.** A program that the store has got its name and lost its parts before its parts were made (`GraphRepository.load`, `ComponentCode.bind`). A link that then failed at one part left a program that ran with the library compiled since. The same happened to a program that is a part of another one, when that one was linked. The section: "A compile that is refused leaves the last good program in place" | `6d93f56bff` | `ComponentStoreJUTest.testARefusedLinkLeavesTheProgramAsItWas`, `testALinkOfAnotherProgramLeavesAPartsOwnParts` |
| **A valid program did not compile where the checker fails on another component.** The code generator asks the component that declares a numeral's coercion for its facts, which checks it (`GraphRepository.ownFacts`). A refusal was caught, a failure of the checker itself was not. On the old code the program compiles | `fbb4b0eb2f` | `ComponentFactsJUTest.testAFailureOfTheCheckerOnAnotherComponentIsNotTheReaders` |
| **The byte oracle called every component different.** `byte-oracle/jarcmp.py` compares each jar of two folders by its path, and the store's own jars have the build's stamp in the hash of their names. `oracle.sh` compares two builds, so it could never pass again. The worker's points did not name it | `47d88ecb52` | below |
| **The checker count of a text that comes back** took the crash line of the last table, which can be another text's. The gate reads that as CRASH CHANGED, which is red | `44f8ca9132` | `checker-count/test_run.py`, `test_a_text_that_comes_back_has_no_errors_of_the_one_between` |

`be9c80e078` corrects the lines for the record on the first two.

**Red before,** each test over the worker's build:

    the program after a link that is refused expected:<one...> but was:<two...>
    the program that is a part of it expected:<...one> but was:<...two>
    testAFailureOfTheChecker...: java.util.NoSuchElementException: None.get
    - '#crash\tOverloadingChecker CRASHED on List : java.lang.Error: probe\n'
    + '#crash\tnone\n'

**Green after,** `ant compileAll`, `library-build.sh` ("the tree's two libraries stand, asked for in 505 s"), then `ant testOnly` at `fbb4b0eb2f`'s text:

    ComponentStoreJUTest       Tests run: 26, Failures: 0, Errors: 0, Skipped: 0
    ComponentFactsJUTest       Tests run: 4, Failures: 0, Errors: 0, Skipped: 0
    NumeralCoercionFoldJUTest  Tests run: 10, Failures: 0, Errors: 0, Skipped: 0
    test_run.py                Ran 11 tests, OK

**The byte oracle:** two copies of one caches folder with one linked program, the second with other hashes in the names, as another build gives them. Before: 12 jars `ONLY-IN-A` or `ONLY-IN-B`, `jars differing 12`, exit 1, and no class that differs. After: `TOTAL jars 26, entries 604, classes 497, jars differing 0`, exit 0, and with `--flip` on two jars `FLIPS 2, caught 2`.

## My programs

**1. Code from a kept tree against code from a fresh check.** This is the road that is new: after a change of a fact, or of a damaged jar, a component's code is made from the tree that the store kept, read back from its text. I compiled all programs in one JVM, deleted their jars, and compiled them all again in another JVM, which then made only the code (`-debug repository 1` prints no "Expand component"). Exit codes, messages and class files compared:

| programs | jars | classes | differ |
|---|---|---|---|
| all 1,290 of `compiler_tests/`, `library_tests/`, `other_compiler_tests/`, on the prelude | 712 | 8,661 | 0 |
| the 494 of `gate/suite-compiled.tsv`, on the one library | 429 | 4,607 | 0 |

One message differs, that of `XXXImportExceptOperator`, whose two names come in the order of identity hashes. Rung J repairs that order. Among the programs are three whose trees name opened sizes (`NatOpenRun`) and two that name opened types.

**2. A linked program and its parts.** Two parts; one compiled again; the other with an error; `fortress link`, `fortress run`. Old code: a run always takes the newest part. Worker's code: "lib one", then after the refused link "lib TWO". Now: "lib one". With a program whose earlier text comes back beside a broken part, the program compiled last stays. On the one library a program of `tests/` that imports `System` links, runs, links again, runs, compiles and runs.

**3. A component that its reader knows by its api alone,** `CrLib` with a numeral coercion, and `CrUse` with `c: Own = 5`:

| `CrLib.fss` has | old | the worker's | now |
|---|---|---|---|
| an object whose parameter has no type, on which the checker fails | exit 0 | `NoSuchElementException`, exit 1 | exit 0 |
| an undefined name, a syntax error, an unknown import, an unknown Java class, another component's name, or no file at all | exit 0 where run | exit 0 | exit 0 |
| an object that lacks a method | not run | exit 0, and five lines of the checker's notes, "This domain: ()" | the same |

**4. A Java helper** whose method is renamed with its program, and both put back: 42 at each run, old code and new. The wrapper is made at each compile.

**5. Walk:** two programs of one name in two folders, in turn; an edit and its undoing with an old date; an edit of the api and its undoing. Each run prints its own text. Five programs of `compiler_tests/` that import components, under walk at four threads: the same output, old code and new.

**6. Many at once:** nine links of two programs of one name over one folder, three at a time, and five links killed in the midst: each run prints a whole program, and no link of `bytecode_cache/` leads nowhere.

**7. Memory.** The first test of `testFast`'s longest track, the one library's fourteen components in 768 MB from empty caches: the largest heap after a collection is 680 MB, 648 on the old code, with no full collection in either. The check for facts in the midst of a compile costs little there.

**8. Other states:** the caches folder named by a relative path, called from another folder, and moved; `-out`; each early phase before and after a compile; ant's `delete` over a folder with links that lead nowhere. No fault.

## The questions

- **Is it right?** Yes, with the repairs. The specification's sentence is "the new component shadows the old one" (`Specification/preliminaries/overview.tex:141-142`), and the frozen draft's on a linked program "there is no effect on Gary" (`Specification-1.0-frozen/preliminaries/overview.tex:380-390`).
- **Did the test come first?** Yes. The worker's transcript has `Expected failure:` before the run of patch 0001's test alone, then `Tests run: 14, Failures: 14`; the same for its own method, `expected:<edit...> but was:<link...>`. The failing runs of the later patches' methods are the probe's and the rehearsal's, quoted.
- **Does each test say what the specification says?** Those on shadowing and on a linked program do. The others hold the store's own properties, on which the text is silent.
- **Complete?** The two tools above were left. The code generator has one road to another component's facts. It also reads the headers of other components' classes, which is R-1610, open and named.
- **The smallest change?** Yes.
- **Has a loud failure become a quiet value?** One, by design: a component that is refused, or on which the checker fails, gives its reader no constant, and the place calls the coercion at run time. The component's own compile shows the failure.
- **Is the record true?** I opened the lines that the report cites. Two sentences were wrong and are corrected (`be9c80e078`).
- **The checker count and the distance:** the report gives the worker's own runs of the count, of its commit `b5a6fc19ba`. I ran neither after my repairs.

## What stays

- The checker's notes on an object that lacks a method are printed also when that component is only checked for its facts. The exit code and the errors are right. The line for FACTS says so.
- `GraphRepository.namesOpenedType` has a component checked again whose tree names an opened type. It does not look for opened sizes. The comparison above holds three such programs, and no class differs.
- A failure of the checker is not kept, so such a component is checked again at each compile that asks it.
- The points of the report's section 7 stand. For the skill, `record.md` has one more line, on `jarcmp.py`.
