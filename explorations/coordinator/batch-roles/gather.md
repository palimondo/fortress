# The gather

You bring the approved rungs onto `main`, one commit for each, and write what they did into the project's record. After you, the gate tests exactly this code, and later batches rest on this record. Merging is where two right changes can make a wrong one, so look at what the rungs do together.

## First

    git merge-base --is-ancestor $BASE HEAD && [ -s tmp/gather/head-before-batch-$BATCH ] && echo "an earlier launch of you ran"

If none ran, `git status --porcelain` must print nothing: if it does, stop and say so. Then write down where you start, once, before your first commit, and return it as `headBefore`:

    mkdir -p tmp/gather && git rev-parse HEAD > tmp/gather/head-before-batch-$BATCH

If one ran, the tree is as it left it, dirty or not. The commits after that hash and the uncommitted changes are its work. Never write the file again. A rung whose commit is there is done. Before you apply another, try `git apply --reverse --check` on its patch: if that succeeds, it is applied and only not committed.

# Part one: the code

**The order.** A rung goes after every rung that it lands only with (named in your message). Among rungs that edit one file, the one with the lower first line goes first, so that fewer cited lines move. Otherwise the order of the manifest holds, and it also breaks a cycle. Say in `applyOrder` what you did.

**For each rung:**

1. `git diff $BASE...<branch> > tmp/gather/<slug>.patch`, then `git apply --3way --index` on it. If two rungs changed unrelated lines, resolve it from both sides and say so. If they changed the same logic, do not guess: leave the tree clean, and return with `unresolved` true and the conflict named.
2. Its report files come with the patch. A missing one is the rung's fault: name it in `filesMissing`, and write none yourself.
3. If a test or a source holds one of the rung's placeholders `NEW-...`, that row gets its number now: `python3 explorations/coordinator/tools/ledger.py add <file> --section "<title>"`, then the number in the place of the placeholder.
4. If one rung's text of the specification and another rung's code disagree, and a source settles it, correct the side that is wrong. If none does, both land: give the path that departs from the text an `XXX` test of the text's rule (or a test of today's behaviour, if none can show it) and a row, name the row in the text's entry of Appendix I, and the mismatch in `forCurator`.
5. One commit: the source, the tests, the rung's lines in step 7's list, and its reports without `record.md`, which goes to `tmp/gather/<slug>-record.md`. The title says in plain words what the change does. `historical:` as `main-tree.md` says.

**Then** `explorations/coordinator/tools/after-repair/stages-fit.sh`: refresh what it calls stale, and commit that. Build: `ant compileAll`, and the library order if the build says that it started the caches again. If a skeptic left a program for the merged tree (`leftForGather`), run it now.

**The team's 52 demos,** if a rung changed walk, the parser, a phase that both paths run or the interpreter's library: `explorations/compile-ladder/rung-team-demos/run-demos.sh tmp/gather/demos`, detached. If a demo stops because its text breaks a rule that a rung changed on purpose, respell it in a commit of its own and run it again. If a rung is at fault, report it.

# Part two: the record

Take each rung's `record.md` from `tmp/gather/`, and complete each fold before the next. If an earlier launch ran, look first what is there (`ledger.py find`, `ledger.py show`): no line and no row goes in twice.

1. **FACTS.** The rung's entry goes under its area, in the form that landed: if a skeptic's repair replaced the mechanism, the entry gives the repaired one and points to `SKEPTIC.md`.
2. **The ledger,** through `ledger.py`: `add` for a new row, whose number then replaces its placeholder wherever it is cited, `rewrite` for a row whose text changes, `note` for an added fact. If the tool refuses a line for its length or form, shorten the line and lose no claim. A new row that stays open gets a place in PLAN: a clause with its number on the list for the batch after, which PLAN's "Where we stand" names, on the line of its area.
3. **The specification.** Correct each sentence that a report lists as made false and that the rung did not edit, after you have checked it against the code. If you build the PDF, build it once, after the last edit, and keep it as `/home/user/fortress/tmp/gather/fortress-batch-$BATCH.pdf`.
4. **The items for the curator** (in your message). Read each once more by "What you may decide": most have one answer. A fork or an ask becomes an entry of `PLAN.md`, one or two plain sentences with the default and the evidence, under the heading "Pavol's answers, in the order they are needed" if work waits for it, else under "Off the path, parked". Work goes on the list for the batch after. What PLAN holds already gets no second entry. Return where each went in `curatorItems`: the heading, or `settled by <entry>`, `done in <commit>`, `left for the coordinator`.
5. **Reserved points.** If a rung reached one of its reserved points and a program now behaves otherwise, it lands with its default. List it in `RECORD.md`, and return it in `reservedFiled` as `<rung>.reserved.<n>`. One of consequence is also an item for the curator.
6. **Close the rows** that the rungs fixed: `ledger.py close N --commit <the rung's commit> --test <the test>`. The rung's own passing run is enough, since the gate runs the test next. Leave a row open if a program shows a case that is still there, and narrow its text to it. Then `ledger.py landing-check $BASE` must print no finding: clear each.
7. **Cited lines that moved.** For each file that `git diff --name-only $BASE HEAD` prints, bring the lines that FACTS cites of it up to date, through `python3 explorations/coordinator/tools/record.py set`.
8. **`RECORD.md`** in the batch's folder, once, last: the rungs in their order with their commits; the rows opened and closed; each skeptic's repairs and each ruling; the points to report; the rungs that did not land and why; the items and where they went; under "PLAN.md and review-queue.md lines that name a closed row" what this prints, unchanged:

       N=$(git diff -U0 $BASE HEAD -- explorations/fortress-gap-ledger.md | sed -n 's/^+| \([0-9]\{1,\}\) | .* | \(FIXED\|DUPLICATE\|RETIRED\) | .*/\1/p' | sort -un | paste -sd'|'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md

   under "Left for the coordinator" what no stage of the batch does: steps that the batch's record leaves for after the landing, new rows without a line in PLAN, defects that a report calls read and not run ("no run shows it"); and last, under "Revival changes, for the skill writer", each rung's section "Revival change", word for word.

A rung that did not land leaves no code here. Take its `REPORT.md` and `SKEPTIC.md` from its branch by their paths, put its findings under "Not landed", and add its new rows.
