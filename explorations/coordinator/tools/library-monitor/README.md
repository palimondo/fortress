# library-monitor: the rest of the library under the checker, at every gate

The gate's library monitor runs the compiled checker over the components of the interpreter's library that the distance stage does not check, and reports what moved since the last landed gate. It is **report-only**: it never turns a gate red, whatever it finds, as the checker count's total and the distance stage never do (POSITIONS.md, P-39; FACTS.md, F-53). Its script exits 0 in every case, a failed run included, and the gate's step 9 appends its lines to the summary without reading them as a verdict.

## Why

The distance stage checks fourteen components and their apis (F-53). The rest of the library had no measure between landings: the switch-over inventory's sweep (`explorations/perf-probes/switchover-inventory/REPORT.md`, section 1.3) found that, between climb batch 22's code and climb batch 41's, of 623 earlier error sites 523 stood, 100 were gone and 82 were new, and no gate had seen the move. F-290 holds the counts at climb batch 41's code: 605 distinct component errors in 25 of the 38 components, 100 api errors in 9 apis, 19 crash rows. The curator's decision of 2026-12-14 ("Agreed." to option 3, with the monitor added now) asked for this monitor so that drift outside the fourteen is never invisible again.

## What it runs

`run.sh` adopts the inventory's `sweep.sh` method: the distance stage's own `../distance/run.sh`, unchanged but for its target list, over `Library/FortressLibrary.fss` first (so that its apis, at any depth, are checked with every stage, as in the stage), then every component of `Library/` and `ProjectFortress/LibraryBuiltin/` outside the stage's fourteen, the compiler's four files and `GeneratorLibrary`, in name order, then `ExecutableProbe.fss` (a copy of the inventory's two-line program, so that `Executable`, the one api without a component, is checked). The stage's shadows, driver and caches go to the scratch folder; nothing is written into the tree. Its usage is in its header:

    explorations/coordinator/tools/library-monitor/run.sh <out-file> <scratch-dir> [baseline-sites]

`monitor.py` turns the stage's table and errors.py's per-site list into the report. Its classification is the inventory's: `percomp.py`'s rows (the first unit that printed the error, `classify.py`'s class) and `handclass.py`'s hand kinds, copied unchanged.

## What it writes

`library-monitor.txt` (the gate writes it beside `distance.txt`), tab-separated, every row tagged:

- `#library-monitor`: what ran; it restates that the monitor never turns a gate red.
- `#total`: distinct component errors and the components with errors, api errors to each api's first failing stage, crash rows. `#stopped`: a target that stops before the checker, as `Avl.fss` does (R-830).
- `#component`: one row a component: errors, api errors, crash rows.
- `#delta`: against the baseline site list, the sites that stand, are gone and are new, by a loose key and by an exact key. The exact key is the inventory's `compare.py`'s (the file and the message with every span cut). The loose key also cuts static arguments, numeral types and the list of an export error's unmatched declarations, so that message drift alone does not count as a move.
- `#delta-component`: each component whose sites moved: was, now, gone, new.
- `#gone`, `#new`: each site that moved, by the loose key: component, hand kind, location, message (cut to 240 characters).
- `#crash`, `#machine`, `#shadow`: the stage's own rows. `#seconds`: the wall time with the shadows' compile, the JVM's, and `FortressLibrary`'s part.

`library-monitor-sites.tsv` beside it: the run's sites, one line each, in the inventory's `sites-b8fccfd90d.tsv` format (hand kind, component, class, kind, location, message). The commit stage lands both with the gate's other outputs (it copies the whole output folder), and the next gate's delta reads the newest landed `explorations/compile-ladder/climb-batch-*/gate/library-monitor-sites.tsv`. Before the first landing, the baseline is the inventory's `sites-b8fccfd90d.tsv`, climb batch 41's code.

The checker's run-to-run variation is 2 to 4 errors in the distance stage (`../distance/run.sh`, its header); a delta of that size need not be a change of the code.

## Its cost

The inventory's sweep over the same targets took 141 s in the JVM, `FortressLibrary` 77 s of it, 2 min 29 s with the shadows' compile, on an idle 4-CPU host (REPORT.md, section 1.7). The gate runs it at step 9, after the distance stage has ended, with nothing beside it. Its first run, on 2026-12-14 against climb batch 41's base build (`b8fccfd90d`, `/home/user/fortress-base41`, with a private scratch folder), took 135 s wall, 2 min 16 s with the script's own report, the JVM 131 s and `FortressLibrary` 71 s of it, on the idle host (load at start 0.00, the 4-CPU Xeon at 2.30 GHz, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1`). So the monitor adds about two and a quarter minutes to a gate. That run wrote 605 errors in 25 of 39 components (`Avl` stopped), 100 api errors in 9 apis and 19 crash rows, a site list byte for byte the inventory's, and a delta of 605 standing, 0 gone, 0 new by both keys; it exited 0.

## In the gate

`gateRole` in `../../climb-batch-workflow.js`, step 9: after the distance stage's comparison, the monitor runs detached into the gate's output folder, and its `#total`, `#delta`, `#delta-component` and `#seconds` lines go into the summary, each prefixed `# library-monitor `. The gate's green does not read them.
