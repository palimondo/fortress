<!-- The disk filled by 723 folders of generated parsers, and the sweep that came of it. -->
- 2026-09-15, before the batches. Each run that imports a grammar left a folder `/tmp/fortress*rats` of 5.8 MB. 723 of them filled the allowance: "no space left on device" (FACTS, "The disk allowance fills with parser-generation temp directories").
- Guard: a sweep in `explorations/experiment/env.sh`, commit cc1dd66a49, 2026-09-15 22:36 UTC: "the parser temp-directory disk deficit recorded with its source (RatsUtil.getTempDir) and mitigated in env.sh".
- Cause removed: ledger R-702, fixed e3623bfec, the JVM deletes its own folder at its end. A JVM killed with SIGKILL still leaves one (F-423).
- The floors of free disk (1 GB before the gate, 500 MB inside step 7's driver, `run-subset.sh:39`) came on 2026-09-17, commit 94cbbb9f33, two days after. Its message names no measurement for the two numbers.
