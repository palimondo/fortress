<!-- The removal of the batch workflow's journal fallback, 2026-12-08, at the curator's word before climb batch 39 launches: a rung worker's result no longer carries the texts of its REPORT.md and record.md, no stage writes either file from the run's journal, and a branch that lacks either is a fault of the rung, which the script reports as it reports a worker that returned nothing; written by an Opus worker for the coordinating session, commit 346449d185. -->

# The batch's journal fallback removed, 2026-12-08

The curator's word, 21:4x UTC on 2026-12-08, before climb batch 39 launches: "We haven't launched the batch yet. We are just planning it, so fix it now." His decision of 20:55 UTC stands: a worker writes its report files with Bash. The change is commit `346449d185` on `main`, pushed to its three refs. It edits `explorations/` only, no file of the original tree.

The evidence for the corrected statements is `explorations/coordinator/process-engineering/report-file-refusal-2026-12-08.md`, sections 2 and 3.1.

## 1. What changed

Line numbers are those of `346449d185`.

### 1.1 The worker's result

- `RUNG_SCHEMA` no longer has `reportText` and `recordText`.
- The worker's "Your result" paragraph (`climb-batch-workflow.js:648`) says that the result is short and carries no text of `REPORT.md` or `record.md`. The worker writes both on its branch through a heredoc (`BY_HEREDOC`, `:586`) and commits and pushes them. A branch that lacks either at its last commit is a fault of the rung.
- A repair round updates the two files on the branch and commits them; every stage after it reads them there (`:864`, and `recoverRungRepair`, `:2037`).

### 1.2 The stages that read the texts now read the branch

- **The skeptic** (`:705-718`). Its brief carries the worker's result whole; it held the texts only to strip them. Its first step runs, in the rung's worktree:

      for f in REPORT.md record.md ; do git cat-file -e HEAD:explorations/compile-ladder/<slug>/$f 2>/dev/null && echo "$f: on the branch" || echo "$f: MISSING" ; done

  It keeps the line that finds the run's directory, which its transcript listings use. Its resume and retry lines no longer name the commit "The worker's report and record, from the run's journal".
- **The gather** (`:1094`). The patch carries `REPORT.md`, `record.md` and `SKEPTIC.md` from the branch, and the gather composes none. `rungTextCommands`, `TEXT_TOOL` and the `textCommands` and `repaired` fields of its brief are gone. `RECORD.md` lists the files of `filesMissing` in place of "every file written from the journal". A rung that did not land has a missing file named, not written (`:1110`).
- **No other stage** read the texts: `grep -n 'reportText\|recordText'` on the script now prints nothing.

### 1.3 A branch without its files

The skeptic's and the gather's `journal-text.py` commands are gone. A missing file is reported in two places.

- **At the skeptic: as a worker that returned nothing.**
  - Where the first step prints MISSING, the skeptic writes, checks and commits nothing. It returns at once with the file in `missing`, a new field of `SKEPTIC_SCHEMA` (`:908`).
  - The script (`:2237-2248`) logs it, for example: "G: its skeptic found REPORT.md missing from its branch at the worker's head, abc1234: a fault of the rung, read as a worker that returned nothing; rung:G runs again as attempt 2 of 3".
  - The worker role runs again through `callAgent`, from its next attempt (the new `from` argument, `:1987-2000`). Its label is `rung:<id>:attempt<n>`, or `resume:<id>:attempt<n>` after a stop. Its head is `retryHead`'s with a `cause` (`:1970`) that names the missing file and tells it to write the file and commit it (`filesCause`, `:2206`). A skeptic follows, labelled `skeptic:<id>:attempt<n>`.
  - The worker's attempts count together (`attemptsOf`): one that returned nothing and one that left a file off its branch spend the same three.
  - After three attempts, `stopRun` stops the run, nothing decided. A resume would read the skeptic's finding from the journal and stop again. So the stop names a new launch with the same args (`FILES_NEXT`, `:2207`), as the disk check's stop does; that launch's workers and skeptics take over the pushed branches. `stopRun` takes the new text as an optional second argument (`:1958-1967`), and keeps its old text for every other stop.
- **At the gather: as a missing file.** A branch that lacks a file at the gather means a repair round removed it or a rung that did not land never wrote it. The gather names it in `filesMissing`, a new field of `GATHER_SCHEMA` (`:1141`), and goes on without it, as it did when a journal command wrote nothing. The script logs it and returns it in the result as `filesMissing` (`:2373-2379`).

### 1.4 The two statements corrected

- **The cause.** `BY_HEREDOC` and its comment (`:581-586`) no longer give it as "four of climb batch 24's seven workers". Claude Code's Write tool refuses every subagent's write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, in any letter case. The comment gives the counts: 186 of 186 refused, `record.md` never, none of 257 Bash writes. It keeps climb batch 24's review as the rule's origin.
- **"Often refuses ... REPORT.md and record.md".** These sentences, at the old `:607` and `:672`, went with the fallback. The manual's `:119-121` now state the general cause, that `record.md` is never refused, and the fault rule.

### 1.5 The manual

It changes in six places: "Rung worker" (`:119-121`), "Skeptic" (`:132` and `skepticText` at `:163`), "Gather" (`:188`), "Rules weighed by what they cost", item 3 (`:307`), "An agent that comes back with nothing" (`:339`), and its "A usage limit stops the run and decides nothing", which now lists three cases (`:345-351`).

### 1.6 The scenario checker

`explorations/coordinator/tools/workflow-scenarios.js`:

- **The worker stub** returns no texts (`:154`).
- **The fallback's two checks** are replaced. The skeptic's "lacks the command that writes the worker's report from the journal" is now a check of the `git cat-file` line and the return at once (`:591`). Its sentinel check is now a check that no brief names `reportText`, `recordText`, `textCommands` or `journal-text.py` (`:582`).
- **A new check of every worker brief**: it says that its result carries no text (`:585`).
- **`--sizes`** drops the texts from a real run's worker results (`:722`).
- **The new scenarios** (`:398-411`):
  - W1: the skeptic finds `REPORT.md` missing. The worker runs again as attempt 2, then a skeptic, and the rung lands with no judge.
  - W2: every attempt leaves the file off. The run stops after `rung:<id>:attempt3` and `skeptic:<id>:attempt3`, nothing decided, and names a new launch.
  - W3: the gather returns `filesMissing`, and the script logs it.

## 2. The checks

The scenario checker, on the edited script:

    $ node explorations/coordinator/tools/workflow-scenarios.js
    ok   W1 R0's branch lacks REPORT.md at its worker's head: a fault of the rung, read as a worker that returned nothing; the worker runs again as attempt 2, told to write it, the skeptic after it finds both files, and the rung lands: gather, gate, review, commit; landed true
    ok   W2 as W1, the branch lacks REPORT.md after each of the worker's three attempts: the run stops, nothing decided, and names a new launch: (no stage after the scatter); stopped: Run stopped, nothing decided: rung:G left REPORT.md missing from its branch at the worker's head, abc1234, after 3 attem
    ok   W3 the gather finds a rung's record.md missing on its branch: logged as a fault of the rung, composed by no stage, the batch lands: gather, gate, review, commit; landed true
    problems: 0

The same checker on the script before the change, `git show bb7c335a68:explorations/coordinator/climb-batch-workflow.js`, ends "problems: 68": W1 to W3 fail, and so do the new checks of every brief.

Climb batch 39's run 1 block, the record's command after its generator:

    $ python3 -B explorations/compile-ladder/plan-39/manifest/gen39.py --run 1
    $ node explorations/compile-ladder/plan-39/manifest/check39.js --run 1
    the tracked script's block equals the generated one; --write splices it
    problems: 0

## Report items

### Defects

- The two statements of section 1.4, in `climb-batch-workflow.js` and its manual, now corrected. They are faults of the batch script, not of the original tree, and need no ledger row.
- None in the original tree.

### Sentences of the specification made false

None. The change edits no code of the original tree.

### Decisions

1. **How the script handles a branch without its files.**
   - *Chosen.* Retries, then a stop. As for a worker that returns nothing (`climb-batch-workflow.md`, "An agent that comes back with nothing"; scenario A19), the worker runs again up to its third attempt, then the run stops and decides nothing.
   - *Not chosen.* A rung state like `worker-died` (`:2221`), which drops the rung and lets the batch go on. A skeptic's refusal, which costs a judge and leaves the rung's code unchecked.
   - *The evidence.* A file left uncommitted is fixed by one retry, whose take-over lines commit what the earlier attempt left. A cause that every worker meets, such as a guard that refuses Bash writes (the analysis, section 4.1), is stopped at the first rung's third attempt, where a dropped-rung state would spend three attempts on every rung.
   - *Its cost.* The run can only be launched again, not resumed (`FILES_NEXT`), as after the disk check's stop.
   - No decision of the curator covers the choice. I acted on the brief's "in the way it reports a rung that returned nothing".
2. **The gather's command for `SKEPTIC.md` went with the other two.**
   - *Why.* The brief says that the gather's commands that write a missing file from the journal go, and `3c36c7ba19` made all three.
   - *What followed.* `skepticText` keeps its word `committed`. Its "full text when the harness refused the write" clause goes, in the schema, the skeptic's brief and the manual: nothing reads that text now, and the guard's pattern does not match `SKEPTIC.md`.
   - *Not chosen.* Keeping the `SKEPTIC.md` command, a fallback beside a removed one.
3. **At the gather, a missing file is reported, and the rung still lands.**
   - *Why.* That was the gather's behaviour when a journal command wrote nothing, and no stage after the scatter runs a worker again.
   - *Where it can happen.* The skeptic checks every worker's files, so only a repair round or a rung that did not land can reach the gather without one.
4. **A worker run again for its files that returns `stopped` is not sent to a stop judge.** Its skeptic checks it. The case needs a worker that stopped only on its second launch.
5. **The labels.**
   - *Chosen.* `rung:<id>:attempt<n>` and `skeptic:<id>:attempt<n>`, so that the transcript listings' pattern `(:attempt[0-9]+)?` finds them.
   - *A known gap.* A null retry of such a call gets a second suffix, which the pattern misses. I left the pattern as it is.

### Points to report

The brief names none.

### For FACTS

None. The change is to the batch workflow, not to the original tree, and the manual holds its rules.

### Commands

- `OUT39=<dir> python3 -B explorations/compile-ladder/plan-39/manifest/gen39.py --run 1` writes run 1's block to `<dir>/manifest39.js`. `check39.js` reads `$OUT39`, by default `<repo>/tmp`, which held no block. So the record's check needs the generator run first.
- `node explorations/coordinator/tools/workflow-scenarios.js <script>` checks another copy of the script, such as the one before a change.

### Rules for the skills

None.

### Questions for the curator

None.

### Left as they were

- `explorations/coordinator/process-engineering/batch-redesign.md:61` still says that the skeptic writes the worker's texts from the journal. It records the redesign of 2026-10-08 as it was, so I left it.
- `tools/journal-text.py` stays: other notes and tools use it to read a journal.
