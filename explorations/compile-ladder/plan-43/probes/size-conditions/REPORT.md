# Probe: size conditions, Step 1 (in progress)

Status: baseline runs only; the prototype follows. Probe of `explorations/reviews/size-conditions-design-2026-12-18.md`, Step 1, from `main` at `8bd26313d2` (code as at `059a990bb5`), in a scratch worktree seeded from `fortress-base42`.

## Baseline (base code, no edit)

Programs in `base/`. `SizeWords.fss` is the probe's program; the others are one question each. `base/base-run-lt.txt` is the run of the variants with the word's bound written `b < 5` (`runall.sh`, walk then compile and run).

- `where { b <= 4 }` does not parse, on either path: 'Syntax Error' at the `4`. The ASCII `<=` and `>=` of `IntConstraint` never match: `lessthanequal = "<=":op / ...` (`Symbol.rats:217`), and `op` never yields `<=`, which is a `compOp` (`Symbol.rats:137-141`). `LE`, `≤`, `<` and `>` parse.
- `where { v < 2^(2^b) }` does not parse (section 7, question 4): yes, as read.
- Walk stops at load on any trait's or object's size condition: 'InterpreterBug: Where clause IntConstraint' (`BuildEnvironments.processWhereClauses`, `:1074`, `:1105`). So under walk no program of the words' shape loads today.
- Compiled path, question 2: a `Word[\0\]` whose `lowHalf` declares `Word[\b-1\]` is made and runs (`SizeWordsZero`: prints 1).
- Compiled path, question 3: the checker refuses `z.lowHalf()` on a `Word[\0\]` by the kind range: 'Ill-formed type: Word[\0-1\] / The static argument -1 is out of range for a nat parameter'.
- Compiled path, question 5: `z: Word[\3\] = 9` under `where { v < 2^b }` compiles and runs.
- Compiled path: `Word[\9\]` under the object's `where { b < 5 }` compiles and runs (prints 512).
- A coercion from `Word[\c\]` into `Word[\b\]` is refused, 'Cyclic type hierarchy: Type Word transitively extends/coerces to itself.'
