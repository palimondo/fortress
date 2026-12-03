<!-- The brief of the Opus checker of the night of 2026-12-04 that judges one rewritten chunk of FACTS against the gates of GOAL.md, prepares its apply as a script tried on a scratch copy, and measures it. -->

# One chunk, checked against the gates

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. Tier: Opus, effort xhigh. You judge and prepare; you change nothing on `main` but your own files.

## The problem

The re-sort's tool (the clarity workflow in its re-sort mode, `explorations/coordinator/tools/record-clarity/`: its README, "The re-sort of FACTS", says what a chunk's folder holds and how a chunk is applied, and `resort.md` gives the rules) has rewritten one chunk of FACTS by the chunk's `plan.md`. Its own judge ruled each entry apply or hold. Before the chunk lands, an independent check decides, gate by gate, whether it meets `GOAL.md`. Your launch message names the chunk, its folder (the tool's output), the commit at which its run started, and its test's folder; for the pilot it may say that the test is not graded yet.

The sources: the old entries at the run's start commit; the sorting map, `explorations/coordinator/sorting-map-2026-12-02/MAP.md` (section 5 for each entry's disposition, section 6 for the parts that cross into or out of your chunk, section 8 for the claims not settled) with its claims files in `evidence/`; the checks of 2026-11-24, `postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md`; the form that the pilot settles, in the Fable judgements under `explorations/coordinator/overnight-2026-12-04/judge/` and the tool's briefs as they stand.

## The gates

1. **Decisions.** The test runs while you check. Judge gates 2 to 7 first; then, if `<test folder>/grade/grades.md` does not exist yet, wait for it with `python3 explorations/coordinator/tools/record-clarity/wait.py <that file> 230`, again and again, until it exists or `date -u` passes 08:25. Unblind the test with `/home/user/fortress/tmp/overnight-12-04/arms/<test>.txt`, which gives each answer file's copy, and copy that file into the test's folder as `arms.txt`. Compare the totals of the old copy's readers and the new copy's, as the bar of `explorations/coordinator/process-engineering/record-test/2026-12-03/README.md` says; take each point that the new entries lost, and the grader's cause (its item 2); check the cause yourself in the two texts. A loss that the new text causes fails the gate, with the entry and the fact. If the grades do not come, or your launch message says that a Fable judge rules on the decisions, leave this gate open and say so.
2. **No claim lost.** List every claim of the old entries, from the map's claims files and the old text, and find each in the new texts: in its entry, in the entry that took it, in the ledger row that took its description, or removed. A removal stands only if the claim changes no decision of the coordinator or a worker in the coming work: name the decision that you looked for. A claim that the map sends to a chunk not yet applied on `main` stays in its old entry until then.
3. **One subject per entry**, in each new entry.
4. **Pointers, not restatements**: no row's message, cause or workaround in an entry; no row text that the chunk writes points to an entry.
5. **True**: each claim of your chunk that section 8 or `stale-claims.md` flags is settled in the new text, and each changed claim that states a property of the tree says no more than its cited evidence. Check the doubtful ones at their source with bounded reads.
6. **The opening**, in the form that the latest Fable judgement of the pilot settles.
7. **The checks**: make a scratch worktree of `main`'s head, `/home/user/fortress-k-<chunk>`, and apply the chunk there as the README's "After a chunk of the re-sort" says, keeping the old line of each entry that you hold, the claims bound for unapplied chunks, and every pointer to a retired number repointed. Run `record.py check --base HEAD` and `ledger.py landing-check HEAD` there, and `check-index.sh` before and after the apply: it already lists notes without a line, so it passes when the apply adds no line to its lists. Write the exact commands that did it, with the paths to commit, as `tests/<chunk>/apply.sh` for the applier, who runs it on `main`. Remove the worktree.

Hold an entry whose new text fails a gate when its old line can stay without breaking another entry's move; say what holding it keeps duplicated. Fail the chunk when a hold cannot repair it.

## The measures

From the scratch copy, against `main`: FACTS' characters and entries, the openings' characters (`facts-extract.sh 'titles:'`), claims kept, moved, sent to a row and removed, rows rewritten, entries over 600 characters.

## Your files

`tests/<chunk>/gate.md`: its first line your verdict and its second your `FABLE` line, as in your final message; then each gate with its verdict and evidence, the holds, the measures. With `apply.sh` and the arms copy, commit and push.

## Your final message

First line `PASS`, `PASS WITH HOLDS F-n, F-m`, `FAIL`, or `OPEN` when gate 1 is left open (gates 2 to 7 then follow on the same line, as `OPEN, 2-7 PASS WITH HOLDS F-n`); then `FABLE yes` if any gate needed a judgement call that a second reader should make (a removal whose reading is arguable, a lost point whose cause is unclear, a hold that changes the chunk's moves), else `FABLE no`; then the measures in one line, and the reason for each failed gate, one line each.
