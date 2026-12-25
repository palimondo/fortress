<!-- Rung S of climb batch 46: the check of a unit is a list of steps, each run once those that it needs are over, the code generator goes on after a declaration that it refuses, and an error that only follows from another is left out. The patch as applied, three cases in which it hid an error of its own standing or an error was told on neither compiler, each with its test, and what the tests on this tree say. R-1286, R-1292, R-1481. -->

# Every error of a compile

Rung S of climb batch 46. Branch `wip/rung-every-error`, base `595ec192c3` (the batch's base with the patches of E, J, P, M, A and R). Java and Scala paths are under `ProjectFortress/src/com/sun/fortress/`, tests under `ProjectFortress/compiler_tests/`. The probe's report, `explorations/perf-probes/all-errors/REPORT.md`, has the design (section 3), the reason for each changed test (section 4) and the wide comparisons (section 5). None of that was run again.

A *follow-up* is an error that an earlier one can have made, and that can go when that one is repaired.

## 1. What was wrong, and what changed

The check of a component ended at the first step that found an error, and the code generator at the first declaration that it refused. A programmer repaired one error to learn of the next, and in two cases the error told was the wrong one (R-1286, R-1292).

**The patch,** commit `9960657417`, applied unchanged, with no hunk that did not fit: after both files `git diff 9960657417` was empty.

| commit | what |
|---|---|
| `4de7756d02` | the tests of the patch |
| `48967ae8db` | its code: `StaticChecker.STAGES`, `FollowUps.scala`, `codegen/Refusals.java`, `Shell.useSettingsOf`, and the two counting tools on the compiler as it is |

**What I changed beyond it.** Reading `FollowUps.scala` against the rung's "Where to look" showed two rules that match by bare word, and trying them showed a third fault, which both compilers have.

| commit | fault | mend |
|---|---|---|
| `10085bfe34` | Beside an api's error, `Refused.namedBy` compared every word of an error's text, and every name of the code at its place, with the names of the refused declarations. An api's refused function `check` hid each "Could not **check** call to function ...". At an error whose place is a whole object, as of a missing body, one call of a refused function in any member hid it. | A type counts in any word of the text but the first, which is the message's own. A function or method counts where the text writes its header out (`area(f: ...)`). At a whole trait or object the code that counts is its header. |
| `10085bfe34` | `Refused.remaining` left out an api's declaration that the component lacks if anything of its name was refused, a method or a local function too. No method can satisfy an api's function. | It compares with the names of the refused declarations at the top level (`topLevel`). A type with a refused member still counts (`owners`). |
| `2188f96c79` | `impls/Decls.scala`, `SLetFn`: a block whose body found no type was given up before its local functions were checked. Where the body lacked its type because of a local function's error, neither compiler told it: the old one stopped with '** bug! Result of typechecking still contains intermediate nodes', the tree beneath this patch with 'A defect of the compiler, found in the tree that the type check left'. | The functions are checked also then. The body is still checked first, so an accepted program meets the same steps in the same order. |

The third is the original team's code. It is mended here and not only recorded (P-180): it is a small edit in a file that the patch changes, and it is what the rung promises. It was the cause of R-1481 too: `Library/SetClosure.fss`, which died without a message, is now refused at three places with the reason.

**The way of the team that this follows.** `ErrorLog` and their type check collect the errors of all declarations; only the steps around them returned early. The specification counts on it (section 2).

## 2. The specification

No passage says how many errors one compile reports: `git grep -n -i -E "report[s]? (all|every)|all static errors|the first (static )?error" -- 'Specification/*.tex'` finds none.

What a compiler tells of an invalid set of declarations it does say, and R-1286 departed from it, `Specification/advanced/overloading.tex:382-396`, "Meet Rule":

> The Meet Rule shall not be difficult to obey, especially because the compiler can give useful feedback. [...] the compiler reports that these two declarations are a problem because of ambiguity and suggests that a new declaration for foo(ZZ64, ZZ64) would resolve the ambiguity.

**Sentences made false:** none.

## 3. The tests

### The patch's eleven, on the base build's code

`old-fortress.sh /home/user/fortress-base46 <folder> junit <the 11 .test files>`: `Tests run: 11,  Failures: 11,  Errors: 0`. I had foreseen ten. The eleventh failed by its path alone: `${FORTRESS_AUTOHOME}` in a `_equals` key is the base build's folder there, and the program lies in this tree. So I ran copies of the eleven whose `STATIC_TESTS_DIR` is their own folder:

```
Expected failure: 11 tests, 10 failures; XXXOverloadedNameBesideRefusedField passes
File Compiled0.v.fss has 1 error.               expected 2
File CoercionTieEachTime.fss has 4 errors.      expected 5
File ErrorsOfApiAndComponent.fss has 1 error.   expected 3
File ErrorsOfEveryStage.fss has 2 errors.       expected 7
File FollowUpErrorsNotShown.fss has 3 errors.   expected 5
Tests run: 11,  Failures: 10,  Errors: 0
```

The other five failures: `XXXGenericMethodNoMeetTieBesideTypeError` misses 'Invalid overloading of tb in object Both', `XXXOverrideReturnTypeTieNoValueCall` the override's refusal, `XXXRefusedDeclarationsAllReported` shows one refusal of nine, `XXXRefusedInBothComponents` one of two, `XXXRefusedCodeBesideTypeError` the refused code and not the type error.

**The one that passes** guards the meeting of this patch with rung A's (`together/REPORT.md`, section 3, point 5): the old code stops at the first refused field, and so shows the one right refusal.

### The three of my own

Each failed first on the patch as it stood (`48967ae8db`), as foreseen:

| test | what it holds | before |
|---|---|---|
| `XXXErrorsOfApiAndComponent`, extended | the api's refused function is named `check`, and an object without a body for an inherited method calls it | 2 errors for 4 |
| `XXXMissingBesideRefusedMember`, new | a missing exported function `size` beside a refused method `size` | 1 for 2 |
| `XXXLocalFunctionErrorReported`, new | an error in a local function that takes the block's type away, and one beside an error of the block's own | 1 for 3 |

### On the change

At `2188f96c79`, after `ant compileAll` and the library order:

```
ONE_JVM=1 .../merged-tests/junit.sh own ProjectFortress/compiler_tests <the 13 .test files>
OK (13 tests)
ONE_JVM=1 .../merged-tests/junit.sh local ProjectFortress/compiler_tests <70 .test files>
OK (70 tests)
FORTRESS_THREADS=4 ant testOnly -DtestPattern=DeclarationChoiceJUTest
Tests run: 5, Failures: 0, Errors: 0
python3 explorations/coordinator/tools/checker-count/test_run.py       Ran 14 tests   OK
python3 explorations/coordinator/tools/distance/test_classify.py       Ran 11 tests   OK
```

**What was searched, run and left.** For the patch: nothing, since the search is made (the batch's record, "Checks left"). For my change in `SLetFn`: the refusals (`XXX*.test` with a compile, link or typecheck) of the five compiled folders whose program holds a function declared inside a function or method, found by its indentation. 72 were found, all in `compiler_tests/`, two of them among the thirteen; the search takes too many rather than too few, since it also counts a declaration in an indented component. All passed. For my change in `FollowUps`: only a program with an error in an api, or with a missing exported declaration beside another error, comes there; of the patch's tests these are `XXX0v`, `XXXErrorsOfEveryStage`, `XXXErrorsOfApiAndComponent`. Not run: walk's tests, which never reach these files; the byte oracle, since the mends change nothing for a program without an error.

Programs by hand, on the change: a type of the api whose header is refused still hides a call that names it only in its message (`take(t)` for `t: Tile`); the missing body of an api's method that is itself refused stays hidden; a missing exported function stays hidden beside a top-level one of its name whose type comes of a refused body.

## 4. Decisions

1. **To mend the three faults here, and not to hand them on.** The other way was to name them for the skeptic. Two are the patch's own, and the third is the rung's promise in a file that it edits; what decided it is P-180.
2. **A function counts in a message only where its header is written out.** Other ways: a list of the messages' own words, which every new message makes stale; or no text at all, which would show the missing body of an api's refused method. The code at the place names a called function already.
3. **A missing exported declaration still gives way to a refused top-level one of its name, also where the two have different parameters.** The export check reads a name's declarations as one set (`ExportChecker.satisfyingFunctions`), so the refused one can be the reason. Showing it would be the other way.
4. **The local functions are checked after the block's body, as before,** not ahead of it, which is as simple but changes the order of an accepted program's steps.
5. **The rows that cite the edited files stay,** but R-1286, R-1292 and R-1481. The patch was finished and tried as a whole; the some 60 open rows that cite `CodeGen.java` or `Functionals.scala` are defects of single constructs, and none is about what is reported.

## 5. Points to report

- **An error that is told no more, beside the report's follow-ups: none.** Both of my changes to `FollowUps` show more.
- **A test of the team's whose expected text changes, beside `XXX0v`: none.** `CoercionTieEachTime`, `GenericMethodNoMeetTieBesideTypeError` and `OverrideReturnTypeTieNoValueCall` are the revival's (`git cat-file -e a874948ac:<path>` fails for each).

## 6. For the skeptic

- **Names are still compared as bare words** in `Refused.spread` and in the code at an error's place. A refused method `get` of an api hides an error whose code calls another type's `get`. The rule has no types to tell them apart. I left it: the error comes at the next compile, as it did before the rung. (The skeptic changed this, and what section 1 says of the code at an error's place: `SKEPTIC.md`, "What was wrong, and the repairs".)
- **What the check dies on is hidden beside any error** (the probe's decision 4). It stays so.

## 7. Defects found

- `Library/SetClosure.fss` writes `BIG UNION[\T\]` at a `T` without a bound: row NEW-S-1.
- An error's place ends before its code does, by two columns at a string literal: row NEW-S-2.
- An error at an operator application gives the place of one operand: row NEW-S-3.

## 8. Rule for the skills

A `.test` with a `_equals` key that names a place cannot pass through `old-fortress.sh ... junit`, whatever the old code prints, because `${FORTRESS_AUTOHOME}` is the base build's folder and the program lies in the worktree. So its failure there proves nothing by itself. Copy the program and the `.test` into one folder under `tmp/`, and set `STATIC_TESTS_DIR` in the copy to that folder.
