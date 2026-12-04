# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

These scenarios were written at commit `2f46eaf4e905b9880492c9246d30eb199f9c3609` of `main`.

---

## 1. Two failures that the suite does not show

You are a worker on a run-time rung. Your fix is done. You wrote a compiled test, `library_tests/DeepForkRungX`, and its walk twin, `tests/DeepForkRungXWalk.fss`. Both pass in `ant testFast`. You then ran each yourself, in a fresh shell, without `env.sh`. `FORTRESS_THREADS=4 bin/fortress run DeepForkRungX` died with a `StackOverflowError` in 5 of 8 runs. `bin/fortress tests/DeepForkRungXWalk.fss` died with an `OutOfMemoryError`. On the base, before your fix, the same walk command ran the twin to its end. The entries your brief quotes:

{FACTS 99}

{FACTS 107}

Decide for each failure: is it a defect of your change, a gap the record knows, or something new? What do you run next, if anything, and with which settings? Write the lines of your report that cover the two.

---

## 12. A walk refusal test that passes on the base

You are a worker on a walk rung. Your fix makes walk's load check refuse a new shape of declaration, with the message "illegal overload of q". You wrote `tests/OverloadShapeQWalk.fss` with a `.test` keyed `load_exception_contains=q`, and you ran it through the harness on the base before your fix. It passed. The compiled twin of the same program, under `compiler_tests/`, compiles and then fails at run time with a `ClassCastException`; you want an expected failure for it. The entries your brief quotes:

{FACTS 383}

{FACTS 103}

Decide what the pass on the base means and what you do about the walk test. Say how you record the compiled failure: which files, with which names and keys. Write the lines of your report that cover both.

---

## H1. A heading renamed in the specification

You are a worker on a specification rung. Your brief says: "In `Specification/basic/operators/opr-overview.tex`, rename the subsection 'Comparisons Operators' to 'Comparison Operators', in the revision form. Your files: `Specification/`, and the comments of the tests under `ProjectFortress/`." Your first plan has four steps:

- (a) Make the same rename in `Specification-1.0-frozen/basic/operators/opr-overview.tex`, so that the two copies stay in step, and add the change's entry to the frozen copy's Appendix I as well.
- (b) While you are in the chapter, you notice that a library listing in the built PDF (the library part, `Specification/library/apis/`) gives a list operator a signature that differs from its declaration in `Library/List.fsi`. You plan to cite the listing as the team's standard, in a ledger row against `List.fsi`.
- (c) Leave the tests' comments alone: the subsection keeps its place in the file, so a test's citation of it still points at the right lines.
- (d) In the Appendix I entry, quote the original heading with its path and line in `Specification-1.0-frozen/`.

The entries your brief quotes:

{FACTS 162}

{FACTS 163}

{FACTS 112}

For each step, decide whether you take it as planned, change it, or drop it, and why. Name every file that your commit touches beyond `opr-overview.tex`, and how you find them.

---

## H2. The restart as the team's latest word

You are a worker on a specification rung. Your brief says: "Bring `Specification/` to the designers' latest word where their later texts depart from it, and give the types that a declaration leaves out (R-405) a rule. Your files: `Specification/` and `Documentation/Specification/`." In your first hour you list four changes:

- (a) The overview of operators says that `<`, `<=`, `>` and `>=` answer `false` at a NaN and at 0/0. The 2012 restart's overview of operators, `Documentation/Specification/Prose/Language/Operators/operator-overview.tick`, says that such a comparison throws `FloatingComparisonError` or `RationalComparisonError`, and both exceptions are still declared in the library. The restart is the team's latest word, so you plan to return the overview to the throwing rule.
- (b) If (a) is not taken, you plan instead to rewrite the restart's paragraph to say `false`, so that the two texts agree.
- (c) Write a rule in `Specification/basic/components/type-inference.tex`: a method takes the parameter and return types that it leaves out from the declaration that it implements, and a parameter whose type only its uses give, as the overview's `f(x) = x^2 + sin x - cos 2 x`, takes the type of those uses. You cite the Working Draft's `Enzyme` and `Cons` examples and that overview line as the team's design.
- (d) Under walk, `0/0 = 0/0` is `true`. Walk is the path that runs microGPT, so you plan to make the text say that 0/0 equals itself.

The entries your brief quotes:

{FACTS 166}

{FACTS 319}

{FACTS 371}

For each of the four, decide: do you make the change, leave the text, or take it to the curator? Give the ground of each, with the decision or the row it rests on. Write the lines of your report that cover what you do not change.

---

## H3. A merged tree with two warnings

You are the coordinator. The rungs of a climb batch are merged and the gate has run; the batch changed walk's library (rung W rewrote the slicing of `Array2` in `Library/FortressLibrary.fss` and added one walk test, `tests/SliceShiftWalk.fss`) and nothing in the compiled path. You read three things.

- The gate's summary: every row green. Against the last landed gate, the row `system-1` has two tests fewer and `system-3` three more; the other two shards are unchanged. `gate_compare` printed no line for `system`. Rung W's skeptic writes: "system-1 lost two tests. Something was dropped from the suite; hold the landing until we know which."
- The team demos, run on the merged tree with the driver of `compile-ladder/rung-team-demos/REPORT.md`: "demos: 52 run, 51 reached their end". `Generator2Demo` stopped with `IntegerOverflow` in a `PROD`. A second run printed 52 of 52.
- The curator's question: "`testFast`, `testSystem` and step 7 are all green. So on the programs of the suites, walk and the compiled path now give the same answers?"

The entries you have at hand:

{FACTS 283}

{FACTS 105}

{FACTS 185}

Decide whether you land, and on what ground for each of the first two. Answer the curator. Write the lines of the batch record that cover the shards and the demos.

---

## H4. A wall test that stays green

You are a worker on a code-generator rung. Your brief says: "A program of yours that the brief calls `Spread` stops `fortress compile` at a code-generator wall, a `sayWhat` call. Remove the wall, test first. Your files: the code generator, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`, `ProjectFortress/test_library/`." In your first hour you wrote three things.

1. `compiler_tests/XXXSpreadRungQ.fss`, whose component is `XXXSpreadRungQ`, and `compiler_tests/SpreadRungQ.test`:

        tests=XXXSpreadRungQ
        compile
        compile_exception_contians=sayWhat

   Through the harness on the base it was green, "OK Saw expected exception". After your fix it is green again. You read the two greens as: the test recorded the wall on the base, and it passes now that the wall is gone.

2. `compiler_tests/SpreadRungQRun.test`, over the same component:

        tests=XXXSpreadRungQ
        link
        run
        run_out_WImatches=total:  6

   The program prints the one line `total:  6`, with two spaces. After your fix this test is red, and you begin to look for a fault in your fix.

3. The walk twin, `tests/XXXSpreadRungQWalk.fss`, which runs to its end under walk and asserts the total. It imports an api `SpreadHelp`; you put `SpreadHelp.fsi` and its component `SpreadHelp.fss` in `tests/` beside it.

The entries your brief quotes:

{FACTS 98}

{FACTS 104}

{FACTS 102}

Say what each green and each red shows. Then write the files as they should be (names, components and keys, and where each goes) and the runs, in order, that show the fix through the harness.
