# Climb batch 44, rung D (rung-checker-choice-of-declaration): the skeptic's verdict

Judged: the worker's head 64e4ebcee1 on `wip/rung-checker-choice-of-declaration`, cut from 5f8704a944.

**Verdict: approved, with one defect repaired.** Of alike calls that make an ill-formed type, only the first was refused. The repair is `6c9e9bc5d6`,
with the gated test `compiler_tests/XXXIllFormedAtEachAlikeCall`. A small rest stays, and I name it as a point to report (section 3). Nothing is contested.
**The gather's lines for the one conflict change**: `evidence/functionals-c-j-d-mended.txt` (section 5).

## 1. The branch against the patches

The patch id (`git patch-id --stable`) of each of the eight commits 728200c838 to e0d212268e is that of its patch file. After them come the worker's repair
`81ed400f52`, its tests and its report. Nothing else is in the diff.

I read the change for what a kept answer reads that its question does not hold, layer by layer: the choice, a reference's types, the overloadings of a call,
the function of a coercion, a type's coercions, a receiver's static arguments.

- **What an argument gives.** Beside its type, the rules read an argument's form only where it is a numeral, a folded constant, an array literal, a join or tuple, a numeral coercion's
  number, or in the argument retry. The question holds the first two; the next three have no shape, and the retry is not kept (`Functionals.shapeOf`, `mayDefault`, `CheckerRules.isRetypable`).
- **What a declaration gives.** An arrow's equality compares its static parameters, its `where` clause and its method's self type, not only its domain and range. The name holds the file and the span.
- **The scope.** Each read of the kind environment on the path marks its reader, `unmetCondition`'s new mark among them.
- **What a kept answer gives.** Here I found the hole: later code reads more of an answer than its value. It reads which node a type is.

The two readings that the section asks for hold, as the worker says. I read both: `KeptRefusal.at`, and `CoercionOracle.byElement` with `noLessSpecific`.

## 2. The defect: an ill-formed type refused once for all alike calls

A call can make an ill-formed type, as `Word[\9\]` where `Word`'s `where` clause asks `b <= 4`. `TypeWellFormedChecker` refuses it after the type check, once for
each call that made it, and it knows those calls by the type's node: `ps.get(i).node eq n` in its `error`. F-237 states the rule: "a second call with the same printed static
argument gets its own error". A kept answer gave the first call's nodes to every call that asked the same, so the others lost their error:

    f(s: Size[\9\], p: Source[\9\]): () = do
      a = wordOf(s)      (* refused *)
      b = wordOf(s)      (* main: refused;  the worker's head: nothing *)
      c = p.word()       (* refused *)
      d = p.word()       (* main: refused;  the worker's head: nothing *)
      g = Word[\9\]      (* refused *)
      h = Word[\9\]      (* main: refused;  the worker's head: nothing *)

The program stays refused, by fewer errors. The section asks that every message stay. No earlier run could show it: no test writes two such calls, and neither do
the worker's calls.

**The test**, `XXXIllFormedAtEachAlikeCall` (a right refusal, so an `XXX` test for good). On the base, by `old-fortress.sh ... junit`: 'File IllFormedAtEachAlikeCall.fss has 6
errors.', `OK (1 test)`. On the worker's head:

    Expected failure: on the worker's build the program has 3 errors, one for each pair, so XXXIllFormedAtEachAlikeCall.test is red: compile_err_matches is not satisfied
    File IllFormedAtEachAlikeCall.fss has 3 errors.
     Saw failure, but did not satisfy compile_err_matches; expected
    Tests run: 1,  Failures: 1,  Errors: 0

**The repair.** An answer that holds an ill-formed type is not kept (`TypeAnalyzer.wellFormed`, `TypeWellFormedChecker.accepts`), in each layer whose types reach the checked tree. A well-formed type draws no
error, so there nothing tells its nodes apart. An ill-formed one goes main's way whole. The question is put once for each answer that is to be kept.

*Two ways not taken.* To give each call fresh copies of the kept types: the checker also reads a type's place, and a copy has the first call's. To make `TypeWellFormedChecker` tell calls apart
in another way: that changes main's messages.

After it, on `6c9e9bc5d6`, built by `ant compileAll` and `library-build.sh`:

    junit.sh mended ... XXXIllFormedAtEachAlikeCall and the three refusals of the rung                    OK (4 tests)
    junit.sh mended ... the 100 .test files of compiler_tests that pin a refusal by its words, and it     OK (118 tests)
    FORTRESS_LIBRARY=one junit.sh mended ... FoldedConstantsOfTwoForms, XXXFoldedRadixQuotientAtQQ, XXXOneLibraryQuickCheckImport     OK (4 tests)
    KeptChoiceJUTest 7, DeclarationChoiceJUTest 4, ReductionMemoJUTest 3, TraitTableMemoJUTest 2, AnswersMemoJUTest 5, ExclusionMemoJUTest 4,
    TypeSchemaAnalyzerJUTest 5, TypeAnalyzerJUTest 4, MethodSizeJUTest 2                                                              all OK
    jarcmp.py of the two libraries' jars, the base build's and this tree's      5 jars, 476 classes and 14 jars, 2,319 classes: jars differing 0
    checker-count/run.sh                                                        #total 0, #locations 0, #crash none

I ran the count stage once, on the repaired build, for its table and not for its time, since the repair adds a walk to every kept answer. I did not run it on the base: the section has the pair.

## 3. What is left: an outer error beside an inner one

`evidence/old-against-new/ill.py` writes calls that make ill-formed types, nested and repeated, in scopes with several bounds. Eight programs of 300 calls (seeds 2 to 9), the base's
checker against the rung's:

| seed | errors on the base | on the worker's head | repaired | of the base's, gone in the repaired | of these, the same words left at a place inside |
|---|---|---|---|---|---|
| 2 | 411 | 301 | 408 | 3 | 3 |
| 3 | 411 | 298 | 407 | 4 | 4 |
| 4 | 370 | 292 | 364 | 6 | 6 |
| 5 | 441 | 330 | 417 | 24 | 24 |
| 6, 7, 8, 9 | 1,656 together | not run | 1,631 | 25 | 25 |

No program gets an error that the base does not give. **Each fault is still refused at its call.** What can go is a second error at an expression around it, as at the `if` of

    z = idg((do two(st, (if i32 = 1 then pm.mw() else p9 OTIMES 1 end)) end))

On main that second error hangs on what the enclosing method has checked before: with `k = pm.mw()` or `k = p9.gw` in front of the statement, main does not give it either. The reason, by reading:
`TypeAnalyzer.pNorm` remembers a type's info by equality, which passes over its place, so a normalised type has the place of the first type that the scope normalised, and
`TypeWellFormedChecker.check` groups errors by that place. A kept answer normalises less, so another type comes first. To mend that is to change main's places, which is not this rung's. It is a point to report,
and `record.md` has the limit for F-237.

## 4. My programs, old against new

`evidence/old-against-new/both.sh` checks generated calls with the base's checker and with the rung's and compares the texts of all refusals, then, for the calls that are not refused, the checked trees. The probe
compared the two on existing programs, and the worker compared kept answers with fresh ones; neither had compared such calls with the base.

| what the calls are | calls | the texts | the checked trees |
|---|---|---|---|
| `scopes.py`: one text of a call in up to nine scopes, where `T` or a size has other bounds and conditions; functions, functional methods, getters, subscripts, operators, sizes, numerals | seeds 11, 12, 13, 51, of 1,200 each | equal, 734 errors in the last | 1,873 calls, 0 differ |
| `misc.py`: inside local functions, object and function expressions, `typecase` arms; overrides, a conditional extension, ties of coercions, on both libraries | seeds 21, 22, 51 on the one library and 31, 32 on the prelude, of 1,200 each | equal | 2,341 calls, 0 differ |
| `lib.py`: the one library's operators, arrays, reductions, comprehensions, `case`, assignments, own numeral types | seeds 41, 43 to 49, of 220 each | equal | 389 calls, 0 differ |
| the worker's `calls.py`, all its families | seed 5, 5,786 calls | equal | not compared |
| by hand: types opened from a `comprises` clause at a `where` variable, 26 calls in pairs | | equal, the made names' numbers too | |
| by hand: a program's own coercion whose number does not fit, a numeral operator, each twice, on both libraries | | equal, 11 errors | |

- Seed 51 of the first two and all of `lib.py` ran on the repaired code, the rest on the worker's head.
- `misc.py`, seed 32, first showed two trees that differ, in the order of an intersection. That was my set-up: a declaration's name holds its file's path below the build's home, and I had run the two codes with two homes. With one, no tree differs.
- In an early run, with two homes too, the crash of R-1346 ('I is not in the kind env') named another place. That row says that its place varies. Twelve later programs of that kind gave equal texts, three of them that crash.
- I widened the worker's `trees.py`, which read a span of two files as a difference.

The change is of the checker alone. Walk does not run it, and it writes no state that threads share, so I ran nothing under walk or at four threads.

**Time.** One run each beside other work: `RationalTest`'s `fortress typecheck` 26 to 29 s with the base's code, 7 s with the worker's and with mine. In turn, two runs each of three programs, the worker's classes and mine: user time
25.0, 25.9 and 25.9, 26.1 s for `RationalTest`, 45.9, 47.0 and 46.9, 49.4 s for a `scopes.py` program, 42.7, 51.0 and 46.3, 48.2 s for a `lib.py` program. I see no slowdown.

## 5. The three rungs together

I applied C's and J's patches and then this branch's whole diff in an index of its own. git stops at the one known place alone, the end of the case of a reference.

**The rehearsal's text for that place would take a part of my repair away**: it keeps a reference's types with `_ => true`. `evidence/functionals-c-j-d-mended.txt` is that text with the two lines. Without them `XXXIllFormedAtEachAlikeCall`
is red at line 20 of its program. Nobody has built the merged text.

I looked for what one rung keeps and another empties. C gives back the count of opened names after a check in the midst of another, and J starts the count of fresh names at each check. D reads the first count only to see whether an answer opened a name, within one computation,
and keeps no answer that holds a fresh name. My repair adds a bound check of types before an answer is kept. In a type whose bound check opens a `comprises` clause, that can raise the number in a later made name, as `E#17`. My programs show no such change.

## 6. The questions of the role

- **Did the test come first?** Yes. The worker's transcript has the line `Expected failure:` before the red runs (calls 9hB57K at 21:39 UTC and xHLxdC at 21:42), the build after its repair at 21:48 (Z57hgL) and the green runs from 21:53 (aeLpt7). An earlier form of `FoldedConstantsOfTwoForms` failed at another assertion than its line said; the report gives the cause, and it was run again red.
- **Does each test say what the specification says?** `literals.tex:340-345` settles `0.25 - 0.75` at `QQ`, and that the folded quotient `1.0/3.0` should convert there too, which main refuses: the row NEW-D-1 is right, and its two `XXX` tests assert the text's answer.
  `inference.tex`, "The expected type", gives `meet(same[\3\](s), pair(s), b)`.
- **Is it complete?** After my repair I know no other call whose verdict changes, and one kind of message (section 3).
- **Has a loud failure become quiet?** It had, in part: section 2.
- **Is the record true?** I corrected in `REPORT.md` that two defects were all, that no message changes, one line number and the gather's text, and in `record.md` the entry on kept answers, the one on F-237 and the sentence on messages.
