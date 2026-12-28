<!-- How the rows of the gap ledger that only say that something works were closed on 28 December 2026: what was run, and with what. -->

# Closing the rows that say that something works

The curator, 28 December 2026: "Close the 114 rows that only say something works". The dispositions are those of `../positive-rows.tsv`. Closed were 127 rows: 113 of the 114 (R-52 was closed before), 13 rows that had been split off such rows since 2 December, and R-219, a gap that is gone. R-613 and R-615 hold open questions and are `CONTESTED`.

- `collect.py` takes the programs that the rows name out of the tree or of git, `run.sh` walks one on the build of `63af91fc98`, and `results.tsv` has each program's exit status. Pass 2 ran the stopped ones again, with `.fill(` of a function written `.tabulate(`, as the library has it now. Not run: the rows of the APL feasibility study and rungs, except R-214 and R-215, and the timings. An exit status of 0 says that the program ended without an error; its values were not compared. Of 109 programs 65 did. The others are programs of the APL rungs and other old ones that pass a function to `fill`, that miss a helper file, that are meant to fail, or that a change of the library stopped. Where a closing line says "Its program still runs", the program of that claim ended with 0.
- `retire.py` wrote the closing line of each row, and `ledger.py rewrite` put them in.
- `SumOwnGroup.fss` and `SumOwnGroupArg.fss` show what is left of R-31: a `SUM` over a user's type runs if the type extends `AdditiveGroup` and no static argument is written.
