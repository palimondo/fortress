# Queue items from chunk c21, run c-run3

No row is held, and no `XXX` test of the chunk is believed to pass (`questions.md`).

- **R-499, question to measure: walk's answer for `XXXGenericPositionalFixed`'s pair since R-159's fix (`6d187d069`).** R-499 now says "walk's answer since R-159's fix is not measured"; no prober ran it in this pass (optional, not a disposition).
   - Landed: R-499's line from `tmp/ledger-pass/c-run3/c21/final.rewrite`. Default: that line.
   - The other way: run `bin/fortress ProjectFortress/compiler_tests/XXXGenericPositionalFixed.fss` under walk. `fixed`: R-499's notes say "walk answers `fixed`"; `tag`: R-499 says "on both paths"; a refusal at load: a new row (R-159's fix does not cover it).
   - Its cost: one walk run of one test program, about a minute.
   - Home: `tmp/ledger-pass/c-run3/c21/questions.md`, `assessment.md` and `check.md`, R-499; R-499.
   - Needed by: the ledger's repair; the next prober run of the pass.
