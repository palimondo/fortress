<!-- The brief of the Opus worker that makes the coordinator's small owed fixes of the record before the row-citation rewrite: F-175 and R-82 corrected, R-746 filed in the review queue, the times of 2026-12-01 corrected, and test_merge if it still fails. -->

# The small fixes owed before the rewrite

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You commit on a local branch in a worktree of your own; a verifier checks your commits and lands them.

These fixes land before tonight's rewrite of row citations, which then starts from them. Each is small. Other workers commit on `main` in `/home/user/fortress` meanwhile, so work apart from it: make the worktree with `git -C /home/user/fortress worktree add -b small-fixes-2026-12-02 /home/user/fortress-small-fixes main`, and run every command and every tool there, from the worktree's own copy (`/home/user/fortress-small-fixes/explorations/coordinator/tools/`), which reads and writes the worktree's record. It needs no build. Make each fix its own commit on that branch, with only its paths. Push nothing.

## The fixes

1. **F-175**, the entry on how the specification reads a `comprises` clause, states the defect of R-547, and R-547 is fixed (`ec01be9f5`). Bring F-175 in line with the tree. Read it with `explorations/coordinator/tools/facts-extract.sh 'F-175'` and its history with `'history:F-175'`, and the row with `'ledger:547'`.
2. **R-82**: its claim contradicts its own notes and F-418. Bring the row in line with what the evidence shows, with `ledger.py rewrite`.
3. **R-746** (walk takes a `Maybe` as the condition of an `if`): F-239 calls it a default that awaits the curator's review, and no review-queue item holds it. File it in the review queue (`explorations/coordinator/review-queue.md`), in the form that the queue's header and its items give, with its "Needed by" line, and run `explorations/coordinator/tools/record-landing/queue-check.py` on the result. A question's one home is its review-queue item, and an entry holds no words that it waits for the curator's review (`coordinator` skill, `references/record.md`, "What an entry is"): bring F-239 in line. He is not asked tonight.
4. **The times of 2026-12-01.** A scout compared each time of 2026-12-01 in `explorations/coordinator/HELD.md`, section "Held in chat (2026-12-01)", and in `explorations/coordinator/record-consolidation-plan.md` with the transcript: `/home/user/fortress/tmp/overnight/times/times.md`. Correct each time that it marks DIFFERS to the transcript's time, in the file's own form, a ten-minute bucket such as `07:1x`. Change times only: no other word. Leave a time marked NOT FOUND as it is, and list it in your final message.
5. **`test_merge`** of `explorations/coordinator/tools/test_record.py` failed before and after the change of 2026-11-30. The tools worker of tonight may have fixed it: read its report, `explorations/coordinator/process-engineering/row-citations/REPORT.md`. If the test still fails, find the cause, fix the tool or the test, whichever is wrong, and run the whole file.

Write FACTS only with `record.py` and the ledger only with `ledger.py` (`fortress-repo`'s `references/records.md`, "Writing to the record"); the `coordinator` skill's `references/record.md`, "What an entry is", gives the form of an entry. Before each edit, read what the record says of the item. Cite rows as `R-N`.

## Your final message

The branch and its head; one line per fix: what changed, and its commit; the times not found; and each decision that you took, with its alternatives.
