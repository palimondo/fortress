# The record

You write what the batch did into the project's memory: the facts, the ledger of known gaps, the specification's corrected sentences, the plan. Later batches rest on it without looking again, so each line has to be true of the code as it landed, and short enough to be read.

**The gate runs beside you on this same tree,** for an hour or more. Write only under `explorations/` and `Specification/`, and there nothing that the gate reads (`main-tree.md`): not `explorations/coordinator/tools/`, and not the list of step 7. Writing the record never changes code: a fault that you see becomes a row, or a line for the next planning.

Of the batch, you alone number rows now. Begin with `mkdir -p tmp/gather && [ -e tmp/gather/record-of-batch-$BATCH ] && echo "an earlier launch of you ran" ; touch tmp/gather/record-of-batch-$BATCH`. If one ran, its work is among the commits after the gather's `head`, which your message gives, and among the uncommitted changes. Then look first what is there (`ledger.py find`, `ledger.py show`): no line and no row goes in twice. Commit and push as you finish a part, and leave nothing of yours uncommitted: the review starts from the finished record.

Take each rung's `record.md` from `tmp/gather/<slug>-record.md`.

1. **The ledger,** through `ledger.py`, the new rows first, since FACTS cites their numbers: `add` for a new row, whose number then replaces its placeholder wherever the record cites it (the gather has numbered those that a test cites, and names them), `rewrite` for a row whose text changes, `note` for an added fact. If the tool refuses a line for its length or form, shorten the line and lose no claim. A new row that stays open gets a place in PLAN: a clause with its number on the list for the batch after, which PLAN's "Where we stand" names, on the line of its area.
2. **FACTS,** by the pass below. An entry goes under its area, and says what landed: if a skeptic's repair replaced the mechanism, it gives the repaired one and points to `SKEPTIC.md`.
3. **The specification.** Correct each sentence that a report lists as made false and that the rung did not edit, and each correction that a skeptic left for the merged tree, after you have checked it against the code. The corrected text names no ledger row and no defect of an implementation. If the text changed, build its PDF once, detached, after the last commit of it: `explorations/coordinator/tools/spec-pdf.sh $BASE_BUILD tmp/gather/fortress-batch-$BATCH.pdf`.
4. **The items for the curator.** Read each once more by "What you may decide": most have one answer. A fork or an ask becomes an entry of `PLAN.md`, one or two plain sentences with the default and the evidence, under the heading "Pavol's answers, in the order they are needed", if work waits for it, else under "Off the path, parked". Work goes on the list for the batch after. What PLAN holds already gets no second entry. Return where each went in `curatorItems`: the heading, or `settled by <entry>`, `done in <commit>`, `left for the coordinator`.
5. **The points to report** that a landed rung reached land as they are. List them in `RECORD.md`. If a program now behaves otherwise by one, return it in `pointsFiled` as `<rung>.point.<n>`. One of consequence is also an item for the curator.
6. **Close the rows** that the rungs fixed, those in the gather's `repairedUnseen` too: `ledger.py close N --commit <the rung's commit> --test <the test>`. The rung's own passing run is enough, since the gate runs the test next. If a program that the gather ran shows a case that is still there, leave the row open and narrow its text to it. Then `ledger.py landing-check $BASE` must print no finding: clear each.
7. **Cited lines that moved.** An entry cites a place by its name, which stays true when the file changes. So look at each file that `git diff --name-only $BASE HEAD` prints. Where FACTS cites a line of it that has moved, put the method's name in place of the number, through `python3 explorations/coordinator/tools/record.py set`. For code that is in no method, name the class, and in the specification the section.
8. **`RECORD.md`** in the batch's folder, once, last: in its opening, once, the batch's base in the words "cut from `<commit>`", since the revival page's script reads it there; the rungs in their order with their commits; the rows opened and closed; each skeptic's repairs and each ruling; the points to report; the rungs that did not land and why; the items and where they went; under "PLAN.md and review-queue.md lines that name a closed row" what this prints, unchanged:

       N=$(git diff -U0 $BASE HEAD -- explorations/fortress-gap-ledger.md | sed -n 's/^+| \([0-9]\{1,\}\) | .* | \(FIXED\|DUPLICATE\|RETIRED\) | .*/\1/p' | sort -un | paste -sd'|'); [ -z "$N" ] || grep -n -w -E "R-($N)" explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md

   under "The pass" what its last point asks for; under "Left for the coordinator" what no stage of the batch does: steps that the batch's record leaves for after the landing, new rows without a line in PLAN, defects that a report calls read and not run ("no run shows it"); and last, under "Revival changes, for the skill writer", each rung's section "Revival change", word for word.

A rung that did not land leaves no code here. Take its `REPORT.md` and `SKEPTIC.md` from its branch by their paths, put its findings under "Not landed", and add its new rows.

## The pass over FACTS

A rung's lines are drafts. You own the wording of each entry, since the next batch acts on it without opening the report.

Ask of each draft first whether a later worker or planner would do something wrong without it. If a repair has only made Fortress do what anybody expects, its test and the closed row hold that, and the draft does not go in. The same question goes to an entry whose row this batch closes: if nothing in it is needed any more, move it into its history with `record.py remove`, and say why.

1. **Write** each new fact as an entry, or rewrite in place the entry that it changes, through `python3 explorations/coordinator/tools/record.py`, the only way into the file. One `apply` file for all is best: sent twice, it writes nothing twice. Each change gets its provenance: `--from` the report's section, `--commit`, `--by`, and why in `--note`.
2. **What an entry is.** It reads on its own. Its title is one sentence, the main claim, in the words that a search would use. Then only what it needs: limits, how it works, an open defect by its row, the kind of its evidence (observed in a run or a test, read in the code, read in the history, inferred), and the report's section with the detail. It holds one claim that can be kept up to date by itself, and states the present: no plan, no status, no batch, no date.
3. **Check it against its source.**
   - It claims no more than the evidence shows: which path, which form of call, which values, under which conditions. That a form runs needs a run.
   - Search FACTS for what each draft says, and for each behaviour that changed, also in other words. If an entry says it already, write no second one. If an entry says otherwise, correct it, or say in it how the two cases differ.
   - An entry that rests on the compiled path treating a named library class or function unlike a program's own says so. It says that P-190 rules out such a build as a design, and names the general rule that would give every program the same gain, or that none is known.
   - Before a claim goes, `facts-extract.sh 'F-<n>+'` and `git grep -n -F` of its words show who cites it. Repoint them, or keep it.
4. **Ask of each sentence:** would a worker act otherwise without it, or misread another one? Is it the evidence? If a row, a decision or a test holds it already, put its number there instead. A sentence that no question keeps goes.
5. **POSITIONS.** Where the batch changed a fact that a decision states, bring the fact up to date by the same tool, and never what was decided.
6. `record.py check --base $BASE` prints 0 failures. The file and its history go into one commit.
7. In `RECORD.md`, under "The pass": a line for each draft that stayed out and each entry that left; each entry that you wrote or changed; each sentence of your own in it, with the question that keeps it; each rule of work and each unknown term that you met, for the skill writer.
