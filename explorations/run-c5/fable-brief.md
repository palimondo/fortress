<!-- The brief of a Fable 5.2 worker, launched on 2026-12-08 at the curator's ask: study Fortress's language, specification, library and the team's own numeric programs for the principles of a canonical form, then build on C5 the shortest canonical Fortress microGPT that keeps the mathematics plain. -->

# C5 with Fable: the most canonical Fortress microGPT

## The goal, in the curator's words

- 2026-12-08, 19:5x UTC: "study the Fortress language, specification, and library to find the most canonical form to express the whole of MicroGPT, like let it first study principles that could allow it to shrink that model even further and build on Opus's work ... we want the pedagogical strength of Fortress language to shine, to keep the mathematical purity of the expression of the matrix multiplication and all the operations that the MicroGPT does."
- 18:4x UTC: "the method signatures contain those types, but only calls supply the static parameters, and like those static parameter flow through method calls ... that would be the native fortress." And: "conciseness is a virtue. It improves readability if you don't repeat the same stuff over and over and over again."
- 15:5x UTC: a canonical form is short and shows spatial economy; a transliteration from another language imports foreign concepts and grows longer.

## Where you start

- `explorations/run-c5/REPORT.md`: an Opus worker's C5, in three variants (flat, split weights, hybrid), each in a short form (what the language should allow) and a running form (what walk runs and the compiled checker accepts). Read the report whole, and every form's files.
- C4, `explorations/run-c4/src/`: the algorithm and its quick check's values.

## Step 1: study

Before you write any code, find the principles by which Fortress states mathematics briefly and plainly, each with its source:

- The specification, `Specification/`: operators, juxtaposition and its typing, operator declarations (`opr`, Unicode operators, enclosing operators such as `|x|`, postfix and superscript operators such as `^T`), big operators, generators and comprehensions, functional methods, static parameters and their inference (`basic/inference.tex`), and the library chapters on arrays, vectors and matrices.
- The library: `Library/FortressLibrary.fsi` and `.fss`, `Array`, `Vector`, `Matrix`, their operators and reductions, and how the library declares an operator.
- The team's own numeric programs, which show how the designers wrote linear algebra: `ProjectFortress/demos/` (among them `BiCGSTAB.fss` and `npbft.fss`), the specification's examples, and the papers under `Papers/` where they show the notation.

Put the principles first in your report.

## Step 2: write

Write the shortest canonical form of the whole of microGPT, forward, backward, Adam, data loading and the training loop, in `explorations/run-c5/fable/`.

Your freedoms:
- Any layout of the weights (flat, split, hybrid or another), and any structure of objects and functions.
- The Unicode operators and names that the language reads. They are the language's own syntax; only Fortify's typeset 2D rendering is ruled out (P-11).
- Operators of the program's own (`opr`), such as an element-by-element product, where the mathematics has one, as the specification allows.
- A component of array operations written in the library's own way, as a candidate for `Library/` (P-27), in `fable/lib/`, measured apart from the model. Edit no file of the original tree.
- C4's and C5's names and conventions, wherever a plainer mathematical form exists.

What stays fixed:
- The algorithm and its values: the quick check against C4 passes within C4's tolerances (as C5's `quick.sh` runs it), and the five training losses match C5's.
- The decisions on record (`POSITIONS.md`). In particular: the model's text is the notation, and no operator becomes a function call to pass a check (P-87); the diagonal keeps its own product and is never a full matrix (P-88); arrays keep their sizes in their types (P-84). Where a decision blocks a shorter form, write the short form beside the running one and name the decision.
- Two forms, as C5 has them. For each gap between them: the short form's text, the refusal with its path and message, the longer form, its cost in characters, and the ledger row that holds it, or a draft row in your report. File no row yourself.
- The checks of C5's running forms: walk's quick check and five-step run, F-58's count command (`check.sh`), and `FORTRESS_LIBRARY=one bin/fortress typecheck` with a planted error to show that the bodies are read.
- Speed is no criterion now (P-29), but name each place where a form trades run-time cost, such as a copy where the library has a view.

Measure characters of code (comments and blank lines removed, a Unicode character counted as one) for the model, the vocabulary, the data and the apis, against C4 and against C5's three variants, as C5's report does.

## Where you work

- Seed a worktree `/home/user/fortress-c5f` from the base build `/home/user/fortress-base39` with `explorations/coordinator/tools/seed-worktree.sh`, on a branch `c5-fable-2026-12-08` from `origin/main`. Nobody compiles in `/home/user/fortress-base39`. The batch planner works in `/home/user/fortress`; do not touch it.
- Commit your files on your branch and push the branch (`git push -u origin c5-fable-2026-12-08`), never `main`.
- Your report goes in your final message; the harness refuses a subagent's report file. It holds: the principles, with their sources; the running form's model text and how the short form differs; the measurements; the gaps sorted by the text they cost; the draft rows; your decisions; questions for the curator.
- Keep every wait under 240 seconds.

## Changed after the launch, at the curator's word (20:0x UTC), sent as a message

- "Give it full freedom." Every constraint under "What stays fixed" but the values is lifted; the same model stays, so the quick check against C4 and the five losses still match. A departure from a decision on record is named in the report.
- The report is a file, `explorations/run-c5/fable/REPORT.md`, committed with the code (written with Bash if the Write tool refuses it); the final message is a short version: the path, the commit, the measurements, the three largest gaps.
