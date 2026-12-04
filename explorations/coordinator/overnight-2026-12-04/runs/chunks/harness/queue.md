<!-- The re-sort's chunk "harness", night of 2026-12-04: the review-queue items that the judge files. Item 1 is the held entry, F-283; items 2 and 3 are the questions that proposals.md writes for applied entries (F-113, and F-17's new row). -->

# Chunk "harness": queue

1. **Does F-283 take the re-sort's rewrite?** The final text says when to run the demo driver by pointing to the skill: "P-79 keeps them running, and the skill's `tests-running.md`, "Outside the gate", says after which changes to run the driver." The skill gives that passage's sources as F-283 and P-79 (`.claude/skills/fortress-repo/references/sources.md:860`), so the fact and the skill would cite each other. His word of 2026-11-24 is that a fact never cites the skill, and that the skill holding a point is never a ground to cut it from a fact. The rest of the rewrite holds: the three files that `tennisRanking` takes in place of a line number, R-986's cause left to the row with "run it again", and "still" cut.
   - Entry: F-283.
   - The default that stands: F-283 as the record holds it, with "The demos run in no suite, so a batch that changes walk or its library runs them again (P-79)", `FileTests.java:810-819`, and R-986's cause in the entry.
   - The other way: the final text in this folder's `proposals.apply`, without the clause on the skill: "The demos run in no suite; P-79 keeps them running."
   - Sources: P-79; R-986; `.claude/skills/fortress-repo/references/sources.md:860`; `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md` 5.3; `overnight-2026-12-02/QUESTIONS.md`, settled answer 6; this folder's `check.md` and `judgement.md`, F-283.
   - Needed by: no planned work; the next re-sort run on F-283.

2. **Is F-113's failure message enough as an inference?** F-113 now says that without `FORTRESS_CACHES` the run step looks in another caches folder and cannot find the program's jar, and that the message 'Could not load ... Resource not found' is inferred from that mechanism, as R-757 records it for a jar missing from a run step's class path. Its cited report section records only a run with the variable set. One compiled `.test` run with `-Dfortress.caches` and no `FORTRESS_CACHES` would show it. The skill's `worktrees.md` states the message as seen.
   - Entry: F-113.
   - The default that stands: F-113 as applied, the message marked as inferred, no run.
   - The other way: a worker runs the one `.test` and F-113 states the message as observed, or corrects it.
   - Sources: `compile-ladder/rung-return-type-rule/REPORT.md` section 4; `bin/run_classpath`; R-757; `.claude/skills/fortress-repo/references/worktrees.md:71`; this folder's `assessment.md` and `proposals.md`, F-113.
   - Needed by: no planned work. Not consequential by this file's test; the coordinator may keep it in FACTS alone.

3. **Is CONTESTED the status of the new row for F-17?** The library order's five compiles once reported exit 0 and left the bytecode cache with no jar; the same commands run again, one at a time, made the jars. No later run of it is recorded, and its cause is not known. The writer filed it as a new row with the status CONTESTED ("unsettled; the notes say why"), since NEGATIVE-BOUNDED needs a failure that reproduces and NEGATIVE-VERIFIED a reproducer.
   - Entry: F-17, and its row R-?1 (`final.add`).
   - The default that stands: R-?1 as `final.add` writes it, CONTESTED, with F-17 pointing to it.
   - The other way: no row until a run shows the failure again, then a row with NEGATIVE-BOUNDED; until then F-17 holds the observation and the rerun itself.
   - Sources: `perf-probes/boxing/REPORT.md` section 1; R-757; the ledger's row template, "status"; this folder's `assessment.md`, `check.md` and `proposals.md`, F-17.
   - Needed by: no planned work. Not consequential by this file's test; the coordinator may keep it in the row alone.
