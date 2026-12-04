<!-- L09's report for the night of 2026-12-04: L08's seven corrections worded (five into the landing's briefs and checks.sh on the local branch workflow-corrections-draft, two into the skills by the skill writer), the skills' branch landed on main, and the landing's branch rebased, tested and left unlanded for the curator's yes. -->

# The landing and the skills: L08's corrections worded, the skills landed

L08's ruling (`judge/L08-landing.md`): **LAND AFTER CORRECTIONS** for both branches, the skills' branch first. The coordinator's launch message changed the brief for the landing's branch: its README says that its briefs change only at the curator's yes (`tools/record-landing/README.md`, "The briefs change only at the curator's yes"), so its corrections are worded and tested on the branch, and the branch stays unlanded and unpushed.

## The skills' branch: landed

**Corrections**, written as `fortress-skills-1204/tmp/overnight-12-04/skills/task-L09.md` (two flags, in the form of `briefs/L06-skill-writer-fixes.md`) and done by the skill writer (`skill-writer.sh resume`, session `43cdae49-…`, 10 turns, 5,812 tokens written to the cache), in its commit `d3edefe72`, `26d920c85` after the rebase:

- **S1**, `.claude/skills/fortress-repo/references/records.md`, "Writing to the record", the hand-over's third item. Old: "If you can name none, leave the fact out." New: "If you can name none, say so: the rewrite after your work decides whether the fact stays." The writer did not take the proposed "the pass decides by its questions": `fortress-repo` never defines "the pass", and uses "pass" for a compiler pass and a passing test; line 86 of the same part already names that step "rewritten to the record's form after your work". The rule is L08's: the worker hands the fact over, and the later rewrite decides.
- **S2**, `.claude/skills/coordinator/references/record.md`, "What an entry is", the split bullet. Old: "Before you split, look for an entry that already holds the claim, and move the text there." New: "Before you split, move the claim to the entry whose opening would lead a searcher for it there. Where no opening would, the claim gets a new entry."
- Each has its provenance line in its skill's `sources.md`. No second cold read, as the brief says for fixes of flags.

**Landing.** `git rebase main` in `/home/user/fortress-skills-1204`: no conflict. `skills-lint.py` on the four changed files (`coordinator` `record.md` and `sources.md`, `fortress-repo` `records.md` and `sources.md`), on the branch and on `main`'s copies: 0, 1, 0, 0 hits on each side, the same hits (`coordinator` `sources.md`'s old quotation); no hit that `main` lacks. `git merge --ff-only skills-2026-12-04` in `/home/user/fortress` at 04:12 UTC: the six commits `e60844e39..26d920c85` are on `main`:

- `e60844e39` coordinator record.md: the form of an entry and the consolidation's steps from the re-sort's pilot; the removal rule of 2026-12-03
- `e3b75dfcb` fortress-repo records.md: a worker's hand-over for FACTS fits the entry's form
- `463dc0d44` record.md and records.md: the cold read's flags on the form of an entry
- `ace727670` record.md and records.md: a pointer's few words say whose a decision is, as the re-sort pilot's second run proved
- `4dc2a12aa` record.md and records.md: the cold read's flags on the few words of whose decision a choice is
- `26d920c85` record.md and records.md: the landing judge's flags S1 and S2

**Push.** Another worker had committed `7f8387045` (K natives) on `main` just before the merge, so by "Pushing" I pushed nothing and waited. That worker's chain then pushed: `git ls-remote` shows `main`, `claude/worker-brief-fable-vnnuv8` and `blinded-fable` all at `753ccdcc4` (K arrays), which holds the six commits. So they are on all three refs, pushed by another worker's atomic push, not mine. The worktree and the branch are kept.

## The landing's branch: corrected, ready, not landed

The five corrections of L08's section 3, in one commit on `workflow-corrections-draft`, "Proposal of the coordinator, not approved: the landing's briefs and checks.sh take L08's five corrections" (`ae350e799`, `f3bac7e66` after the rebase). All files are under `explorations/coordinator/tools/record-landing/`.

1. **No mechanical check of an opening** (`checks.sh`, `judge.md`, `README.md`). `checks.sh` adds a step after `lengths.py`: if the applied file exists (`record.apply`, or `final.apply` at `final`), the bold opening of each entry line (`- F-N **…**` or `- P-N **…**`) is grepped for `R-N`, `P-N` and `F-N`. The step informs (exit 1 when it finds one, shown as "information", so it never fails a round), and its line "openings with a number: F-N, ..." (or "none") joins the summary at the head of `mech-ROUND.md`. The header comment says so. `judge.md`, after the paragraph on held entries: "An entry that `mech-final.md` lists on its line "openings with a number" is held, with the merge or the split that it is part of", the reason, and "Take its blocks out of `final.apply`, and run `checks.sh RUN final` again." `README.md`'s list of the mechanical checks names the step.
2. **F-53 and F-240** (`entries.md`, "What stays as it is", first bullet; `sort.md`, the F-53/F-240 bullet). The commit stage owns the gate's figures "and the sentences that carry them"; "A pointer to a skill, or an account of earlier gates, in these entries is the pass's to cut": in `entries.md` "its change of kind "the pass" makes that cut alone", in `sort.md` "it gets a change of kind "the pass" with that cut alone". `sort.md` adds that the commit stage writing such text again at the next gate is the batch stage's fault, for "For the coordinator" (L08: C98's finding stays the coordinator's).
3. **The subject class's test** (`check.md`, class subject; `sort.md`, first bullet of "What decides a line"). The sentence of L08, word for word: "A claim that the entry's opening does not cover, so that a search by the claim's words would not lead to the entry, is another subject: it moves to the entry whose opening covers it, or to a new entry."
4. **A rewritten row read whole** (`check.md`, class fidelity): "A row of `rows.rewrite` is read whole, also one rewritten only to cut a number, and each sentence of it that states a behaviour is checked against the entry that owns that behaviour's subject, found by its opening (`facts-extract.sh 'WORDS'` and `'titles:'`), not only against the entries that name the row."
5. **One skill passage a bullet** (`sort.md`, "Check the skill in the same way", after "Give it no other home"): "This holds for every bullet of "For the coordinator" that names a passage of the skill, whatever its kind: one passage a bullet."

**Tests, on the branch.**

- `bash -n checks.sh`: no error.
- `checks.sh final`, stub-run on the second replay's run folder (copied from `a0ea9458a` into a scratch worktree at its AT `fc9b75abb`, removed after): exit 0, "every check passes"; the summary is the replay's `mech-final.md` line for line, plus "openings with a number, final.apply: exit 1 (information)" and "openings with a number: F-285, F-314". F-285's opening ends "(F-288)" and F-314's holds "(F-316)", so the judge would now hold both. The figures match the replay's (441,368 to 441,012 characters, openings 61,773 to 61,611).
- The tools' tests, each `cd DIR && python3 -m unittest NAME`: `checker-count/test_run` 5 OK; `distance/test_classify` 13 OK; `record-landing/test_evidence` 8 OK; `suite-compiled/test_judge` "0 problem(s)"; `test_ledger` 26 OK; `test_record` 28 OK.
- `record-landing.js` did not change. The stub runs still pass: `node check-landing.js ../../tools/record-landing/record-landing.js` and `node check-replay.js replay-landing.js replay-37b.json`, "0 problem(s)" each.

**Rebase.** `git rebase main` in `/home/user/fortress-workflow-drafts` onto `8d84e9994`, with the skills already on `main`: no conflict. The branch is 14 commits, `e8fbeabe1..f3bac7e66`, and `main` is its ancestor, so `git merge --ff-only workflow-corrections-draft` lands it while `main` does not touch its files. `test_evidence` and `bash -n` pass again after the rebase. L07's pointers into the new `record.md` (question 2 and question 6 of "What an entry is", "The pass" step 5) now resolve on `main`. Not pushed, not landed.

**For the curator to approve:** the landing's briefs and scripts on `workflow-corrections-draft`, the whole branch (`git diff main...workflow-corrections-draft`, 29 files, +1,608 −107): LF1's corrections 1 to 26 as L04w worded them, L07's pointers into the new `record.md`, and L08's five corrections above. Also, from L08's section 5: his rule of 2026-12-03 applied at every landing; a new one-area sentence from the orientation's admission going to the area's part through the skill writer; P-182 written by a landing from his recorded words; and whether `README.md`'s "The briefs change only at the curator's yes" stays. With his yes, the landing is `cd /home/user/fortress && git merge --ff-only workflow-corrections-draft` (after `git rebase main` in the worktree if `main` has moved), then the push with the two mirror refs. Its first live landing tests what no run has tried: L07's pointers, the chain from Land to the skill's commits, and these five corrections.

## Decisions

1. **The landing's branch stays unlanded**, by the coordinator's launch message and the branch's README, against brief step 3. It was rebased on `main` so that it is ready to fast-forward.
2. **Correction 4's search.** L08 wrote `facts-extract.sh 'ledger-find:WORDS'` for finding the entry that owns a behaviour; that query finds rows, not entries. The brief names the queries that find an entry by its opening, `'WORDS'` and `'titles:'`.
3. **`sort.md`'s paraphrase of the split rule** ("before a split, look for an entry that already holds the claim, and move the text there") quoted the old `record.md` bullet that S2 replaced. It now says the same as S2, so that the brief and the skill do not differ. L08 did not name this line.
4. **The openings step informs and does not fail**, as L08 worded it (a summary line, and the judge holds). A failing step would also stop `final.sh` from committing; that is a stronger rule than the ruling, and is left for the curator.
5. **S1's words** are the skill writer's, not L08's, for the reason above. The rule is the same.
6. **The skills' push** was done by another worker's push, which included the six commits. I made no push of my own.
