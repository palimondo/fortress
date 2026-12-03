<!-- The brief of the applier of the night of 2026-12-04: the one worker at a time that applies checked chunks of the FACTS re-sort to the record on main, one commit and one push per chunk, so that no chunk is ever left half-applied. -->

# Checked chunks, applied to the record

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Opus, effort high. You are the only worker that writes FACTS, POSITIONS, the ledger and their histories on `main` while you run; the coordinator launches no other applier until you end.

## The problem

Tonight chunks of FACTS are rewritten by the re-sort, tested and checked, and land one by one as their checks pass. A checked chunk has a verdict, `explorations/coordinator/overnight-2026-12-04/tests/<chunk>/gate.md`, and an apply script tried on a scratch copy of `main`, `tests/<chunk>/apply.sh`, which follows the clarity workflow's README, "After a chunk of the re-sort". Where the verdict says `FABLE yes`, a Fable ruling, `judge/FJ-<chunk>.md`, overrides its holds. For the pilot, the Fable judgements rule: `judge/R07-pilot-2.md` for the second run, `runs/pilot-2/inference/`, which lands if its second line says `APPLY...`; else the first run, `explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/`, lands if both `judge/R03-reader.md` and `judge/R03-upkeep.md` say `APPLY...`, with the union of their holds; else the pilot does not land. Its verdict's gates 2 to 7 and its apply script are in `tests/pilot-2/gate.md` or `tests/pilot-1/gate.md`. Several chunks touch the same entries where a claim crosses from one chunk to another (the sorting map, `explorations/coordinator/sorting-map-2026-12-02/MAP.md`, section 6, "Order and the parts that cross chunks"), and the record moves under each script after it was tried, so a script can need adjusting.

## Which chunks

A chunk is ready when its verdict's first line is `PASS` or `PASS WITH HOLDS`, its Fable ruling is in where one is due, and `reports/apply.md` records no apply of it. Apply the ready chunks in the order of `VALUE` in `make-args.py`, the pilot first. Where a Fable ruling is due and has not come 30 minutes after the verdict, apply the chunk with every entry that the verdict's judgement call concerns held as well. When none is ready and your launch message says `Wait for more.`, wait with `python3 explorations/coordinator/tools/record-clarity/wait.py /home/user/fortress/tmp/overnight-12-04/NO-MORE-CHUNKS 230`, look again, and end when that file exists and none is ready, or at 09:20 UTC. Without that line, end when none is ready.

## For each chunk

1. `git status --porcelain -- explorations/coordinator/` must show no change to FACTS, POSITIONS, the ledger or their histories. If it shows one, an earlier apply was cut off: restore those files with `git checkout --`, and say so.
2. Adjust `apply.sh` to `main` as it stands: an entry that changed since the try keeps that change; a claim bound for a chunk not yet applied stays where it is; a claim that an applied chunk already took is cut from its old entry now; every pointer to a retired number is repointed; the holds of the ruling are kept as old lines. Try it again on a scratch worktree of `main`'s head when you changed it, then remove the worktree.
3. Run it on `main` as one command chain: apply; `record.py check --base <head before>`; `ledger.py landing-check <head before>`; `check-index.sh`, whose lists must gain no line against its run before the apply (it already lists notes without a line); then one commit, by named paths, of the record files, their histories, the ledger, and the chunk's run and test folders without logs. If a check fails, the chain restores the files with `git checkout --` and commits nothing; report it and go on.
4. Push `main` at once, by `fortress-repo`'s committing part.
5. Merge the chunk's `concepts.md`, if it has one, into the concepts list that the orientation workflow reads, and append its `queue.md`, if it has one, to `explorations/coordinator/overnight-2026-12-04/QUEUE.md`, which the coordinator files in the morning; commit and push.

Begin no chunk after 09:20 UTC (`date -u`): it waits for the morning.

## Your report

Append one section per chunk to `explorations/coordinator/overnight-2026-12-04/reports/apply.md`: the commit, the holds, what you adjusted and why, the measures before and after (FACTS' characters and entries, the openings' characters by `facts-extract.sh 'titles:'`), and any refusal. Commit it with the chunk.

## Your final message

One line per chunk: `APPLIED <chunk> <commit>` or `NOT APPLIED <chunk>`, with the reason.
