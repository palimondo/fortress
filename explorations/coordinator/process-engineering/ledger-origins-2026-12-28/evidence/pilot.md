<!-- The pilot of the study of where the ledger's gaps come from: 24 rows drawn at random, each run by hand on the team's code on 28 December 2026. -->

# The pilot: 24 rows on the team's code

Drawn at random (seed 20261228) from the rows from R-639 on that hold a defect. Each row's test or program ran on the built `sealed-tree` (75cca6683), on JDK 25. Letters as in `../tools/origin.md`. One judge, the coordinator's clone, and nobody looked a second time.

- **T, the same gap in the team's code: 15.** By a run, 13: R-648, R-680, R-704, R-734, R-758, R-759, R-1077, R-1300, R-1301, R-1307, R-1404, R-1498, R-1816. By reading, 2: R-935 (the order comes from a hash table of the team's `ExprDisambiguator`) and R-1419 (an ill-typed line in the team's own test).
- **H or N, not told apart: 8.** The team's code stops earlier, or the way did not exist: R-766 (stops with 'Symbolic type ... is being matched'), R-1569 (`ClassCastException`), R-1698 (duplicate class entry), R-1732 (a type alias in a `where` clause is 'undefined'), and R-828, R-1351, R-1420, R-1468, which show only since the compiler reads the interpreter's library or keeps grammars in its caches.
- **X: 1.** R-1398, an ill-typed test. The file is the revival's own.
- **B, right in the team's code and wrong now: none.**

With 24 rows the interval is wide: T 43 to 79 %, B 0 to 14 %.

Six of the compiled tests stopped at an `assert` with three arguments, which the team's prelude lacks. Written anew with `println`, each showed its row's fault at once. `run_on_old.py` does this by script since then.
