<!-- The orientation workflow's sources mapping, update mode, for climb batch 42d's landing (run 4): what changed in the orientation, and its sources. -->

# Sources mapping: climb batch 42d (run 4)

The base is `.claude/skills/fortress-repo/references/revival-changes.md` at `72a8ea3909` (21,869 bytes), copied whole into `orientation.md` (23,314 bytes after the fix round). Four paragraphs changed, as `admission.md` lists them. One of them became two. The fix round changed three more in a few words. No section was added or removed. The line numbers are the old part's.

## "Dispatch and overloading", the paragraph "Silent defects" (line 32)

- Old: "walk refuses a program's operator that overlaps the library's only with an empty cache, and loads it with a filled one".
  New: "walk refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses them. A second run of the same program loads them. If one of the two is the library's, any run with a filled cache loads them".
  Sources: F-269; R-342. Read in the code: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/OverloadedFunction.java:516-520` compares the two fixities by identity. The two rules are named, and not every refusal, from the runs in `admission.md`, "Inputs": walk refuses duplicates, and a top-level operator more specific than a functional method, on every run. The writer did not repeat those runs.

## "Numbers", the paragraph "Elsewhere a numeral takes its default" (line 91)

- Old: "Elsewhere a numeral takes its default: `ZZ32`, or ...".
  New: "Elsewhere a numeral takes its default, unless a value beside it at a call gives it a type (P-46, below). The default is `ZZ32`, or ...".
  Sources: P-173; P-46.

## "Numbers", the paragraph "Arguments convert by declared coercions" (line 99), its end

- Old: "that one runs: `1.0 s` for `s: ZZ32` is `RR64`'s product."
  New: "that one runs, unless one takes a numeral at the type of a value beside it (P-46, below). So `1.0 s` for `s: ZZ32` is `RR64`'s product, since `1.0` cannot be a `ZZ32`."
  Sources: P-46; F-366 for the example.

## "Numbers", the paragraph "A numeral can run a more specific declaration" (line 101), now two paragraphs

- New paragraph, "Beside a value of a known type, a numeral at a call takes the value's type, not its default, where a declaration takes it at that type (P-46)".
  - The rule, its condition, `Any` and `Number`, and the example `f(n, 7)`: P-46.
  - The silent defect: R-1628, F-599 and F-366. That the rule gives `true`: P-173.
  - The first case that the rule does not settle, `n SEQV 7`: P-46. Its answer today, `false` on both paths: the probe in `preserve.md`.
  - The second case, values of two different types: P-46 does not name which value decides.
- The old paragraph follows it, as "Elsewhere at a call, a numeral can run a more specific declaration than the one that fits its default type (P-46)".
  - Its scope and the example `g(n, 5)`: P-46. That the declaration also runs alone: the probe in `preserve.md`, `only(n, 7)`.
  - Its condition, the examples `k(5)` and `f(1.5)`, and R-1017's line are the old ones. What the rule gives for `g(5)`: P-46; R-1017.

## The fix round, from `preserve.md` and `cold-read.md`

`quiz-grade-1.md` found no failure of the orientation. `preserve.md`'s four failures are fixed in the two paragraphs above:

- failure 1: the condition in the title, the scope of the second paragraph, and `g(n, 5)`;
- failure 2: the first unsettled case;
- failure 3: "runs a more specific declaration where its coercion reaches one", in place of "must reach";
- failure 4: the definition of the value cut, and the second unsettled case.

These changes answer `cold-read.md`, part 2:

- Line 3 (2.3): "Build on it, unless the passage calls it a defect."
- Line 26 (2.15): "counts as an overload too" for "is such an overload".
- Line 95 (2.1): the default of a folded constant, stated for every result. Read in the code: `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:191-195` (`join`), `:227-249` (`written`) and `:312-318` (`/`). `NumeralFoldJUTest.java:160` has `6 / 3` fold into a quotient, not into an integer numeral. The types: P-173.
- Line 95 (2.11): "at a built-in number type". Source: the next paragraph of the orientation (P-174).
- Line 101 (2.2, 2.12): the example `g(n, 5)`, what the rule gives for R-1017, and `(x = 0.1)` in parentheses, as a comparison.
