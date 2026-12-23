<!-- The preparation of the FACTS re-sort's pilot of 2026-12-03: the clarity workflow corrected for the re-sort by the curator's rules of 2026-12-01, with the refreshed sorting map as each chunk's plan, the fixes of the rules test and the night's settled answers; the pilot chunk "inference" with its launch arguments; and the test of decisions set up on the old and the new chunk, with its cost. -->

# The re-sort's pilot, prepared

## For the coordinator

- **Tool**: the clarity workflow, `tools/record-clarity/`, script unchanged. A chunk folder that holds `plan.md` turns on its re-sort mode; every role then reads `resort.md`, the rules.
- **Chunk**: "inference", 30 entries (MAP section 6, the map's own second round). 7 merges, 4 splits, 3 claims out to receivers F-408, F-342 and F-65, 1 in from F-131, about 45 rows named.
- **Launch**: `resort-pilot-2026-12-03/runs.json`, script and args. `plan.md` is in `resort-pilot-2026-12-03/evidence/inference/`. If you launch with the night plan's `out` (`overnight-2026-12-04/runs/pilot-1/`), copy `plan.md` to `<out>inference/plan.md` first. Without it the run is a plain clarity pass.
- **Test**: `process-engineering/record-test/2026-12-03/`. It has 7 scenarios worth 21 points: 5 and 6 of 2026-11-24, and 13 to 17 new. The key, a grader brief for several answer files, and the steps are beside them. Two Opus readers per copy, then one grader (Fable 5.1 by his go, or Opus xhigh). Cost: about 0.7M to 0.9M tokens written and 30 to 45 minutes; about 1.2M with the three openings readers. The pilot run itself: about 1M to 1.5M tokens and one to one and a half hours.
- **Blocks**: none found. The night plan's T1 uses one reader per copy, and two are asked here (section 4). Apply the chunk by the README's "After a chunk of the re-sort". I tried those steps on a copy, and they pass.

## 1. The tool

**The clarity workflow** (`explorations/coordinator/tools/record-clarity/`) is the tool for this job.

- It is the batch mode's way in: it takes chunks, runs side by side as several runs, and gives one folder of judged output per chunk (`postmortem-2026-11-24-record-regrowth/WORKFLOW-DIFF.md`, 3.2).
- The workflow map places the openings of the re-sort's pass in "the clarity writer in the batch mode" (`process-engineering/workflow-correction-map-2026-12-02.md`, "The openings in the re-sort's pass").
- The `coordinator` skill names it for a consolidation of FACTS (`references/record.md`, "The consolidation tools").
- Its trial on 2026-11-24 ran this same chunk (`evidence/pilot-workflow/runs.json`, round 2). So the pilot can be set against that run.

**The other tools, and why not:**

- **The record-landing workflow** works on one landing's range. It does not take chunks of the whole record (`WORKFLOW-DIFF.md`, 3.1).
- **The batch mode's draft** (`postmortem-2026-11-24-record-regrowth/adjustments/record-batch/`) wraps the clarity workflow. It adds scouts, the map's lines and the test. It ran the pilot of 2026-11-24 in a clone. But the curator never approved it (its README: "at his yes it moves to `tools/record-batch/`"), and its grader runs on the alias `fable`, which is Fable 5.2 and against his rule of 2026-11-30.
  - I reused one piece of it: `map-lines.py`, which puts the map's lines into a chunk's folder. The draft's own README names that route: "the map reaches them only through `scout.md`".
  - The test's steps stay those of the kit's README.

## 2. The faults that the corrections answer

These are from the trial of 2026-11-24 and its post-mortem.

- **F1, the map does not reach the writer.** No brief of the tool reads the sorting map. The map reached the run of 2026-11-24 only through `scout.md`, by adjustment 15, which `main` does not hold (`ADJUSTMENTS.md`, 15; `workflow-correction-map-2026-12-02.md`, Part A, 15).
- **F2, the assessor filters out entries that the map changes.** An entry that the assessor keeps is never rewritten, even where the map merges another entry into it or sends a claim to it (`adjustments/record-batch/README.md`, "What it cannot do as it stands"). On 2026-11-24 it passed 17 of 30 entries on. The re-sort writes every opening in the same pass (`record-consolidation-plan.md`, question 1).
- **F3, a claim cannot leave the chunk.** The writer, checker and judge see only the chunk (same section of the draft's README). The refreshed map has 28 parts that cross chunks; this chunk has 4 (`MAP.md`, section 6).
- **F4, a move is not judged as a move.** The checker reads a moved claim as "says less" in the giving entry and "adds a claim" in the taking entry (same section).
- **F5, no list of where each claim went** (same section). The plan's answer to question 1 asks for "a check after the chunk [that] finds every claim at its destination".
- **F6, pointers outside FACTS are not repointed.** A merge left R-589 and review-queue item 188 pointing at entries that no longer held the claim (`evidence/pilot-workflow/test-losses.md`, "Beside the losses").
- **F7, the writer brief contradicts today's rules.**
  - Its step 4 keeps state lines ("Built.", "Still to build:"). `references/record.md` forbids them.
  - Its step 10 keeps the 600 check, and the curator dropped the cut to 600 (plan, "Dropped, at his word").
  - The trial's clone briefs also had adjustment 16's budget ("a budget of 10,200 (17 × 600)", `chunks/inference/proposals.md`). Settled answer 12 drops that adjustment.
- **F8, the rules' failures and gaps** found by the test on 41 entries (`resort-rule-test-2026-12-02/REPORT.md`, section 2). One is a failure: 13 of 25 receiving rows had no room. The tool writes no ledger row at all.

## 3. The changes, each with its ground

Each change is the smallest that does its job. Each brief gets one clause that points to one shared rules file, so that the four roles read the same rules once. The plan says "the briefs carry them once the test below has revised them" (question 2).

### 3.1 `tools/record-clarity/resort.md`, new: the re-sort's rules and files

It holds the rules of 2026-12-01, as revised, for the assessor, writer, checker and judge of a chunk whose folder holds `plan.md`. By rule:

**What the agents read.**
- `plan.md`, then the map's "What remains" (`sorting-map-2026-12-02/evidence/remains.md`, read whole).
- The map's section 8 and the checks of 2026-11-24, per entry, through `facts-extract.sh` queries. I ran both queries.
- The map's dispositions and fates are followed. The rules win where the map left a claim unjudged or a fate goes against them. The ground is the rule test's failure 2.2.2. Its reading "the map only for the subject and the owner" is narrowed here, since the refresh re-judged the claims by the rules (`MAP.md`, "Since 2026-11-24", steps 1 to 4).

**The shape.** These are the plan's shape rule, with the rule test's changes of words:
- further claims come first (2.1.1);
- the opening states the main claim, or what the claims share, with no defect, limit or second claim (2.1.2), and no mark (2.5);
- limits include what is not run or not tested (2.1.3);
- the decision that the entry builds is named (2.1.4);
- a limit that another entry holds is a pointer, and a list of entries is cut (2.1.5);
- each entry states its meaning and its evidence, from its sources (2.1.6, which `references/record.md`, "What an entry is", requires);
- history can be evidence (2.1.7).

**Where a claim goes.**
- The width of a subject is the map's subject. A sentence about the other path that limits the claim is a condition and stays (settled answer 1).
- A subject with no owner gets a new entry (2.2.3).
- An emptied entry is retired, its number is never reused, and every pointer to it is repointed (2.2.4; settled answer 6).
- A worker's choice moves with the claim it qualifies, and names its `deliberate` row (2.2.8; the coordinator's answer 3).
- A choice that is stated as a property is found in the claim's report and marked (2.2.9).
- There is no back-pointer, except where the entry's own claim needs it. This is the rule test's decision 15, bounded by question 5 of "What an entry is".
- A claim or entry that changes nothing for a worker or the coordinator is removed. This is his rule of 2026-12-03, 23:2x (`HELD.md`), which came after the night's answers.

**Defects and rows.**
- The team's-intent check names its evidence (2.2.10).
- The row's message, example, cause and workaround are cut, and the entry's own route stays (2.3.2, 2.6.1).
- Where the row lacks what leaves the entry, the row is rewritten whole, its notes cut for room (2.2.5; settled answer 2).
- A row never points to an entry (settled answer 6).
- A defect with no row is looked up, else filed as a new row, where the specification or the team's design asks for the case; otherwise it is a limit (2.2.6; settled answer 3).
- A positive row's measurement stays in the entry, and the row is listed for closing (the coordinator's answers 2 and 4; 2.2.7 is overruled).
- A closed row's number is cut unless it is the evidence (2.4.1).
- Rows are cited `R-N` and listed in full, never as a range (`fortress-repo` `references/records.md`, "The gap ledger").

**Mechanism and the cut.**
- File, class and method stay; line numbers go (settled answer 5, which corrects the rule test's decision 5).
- What the reader does not need is cut, and nothing "goes to the report" (the plan's cut rule, his words of 2026-12-01).
- A value that each landing replaces is stated once, with its gate (2.4.2).
- A claim found false, beyond its support or citing a thing that is gone is settled by a bounded read before it is placed. Otherwise it is kept, with a question (2.4.3; settled answer 4).

**Entries outside the chunk (F3).**
- The writer writes each receiver's whole line, changed only by the claims it takes.
- The assessor adds the receivers to its list to rewrite.
- A giver keeps its claim until its own chunk runs. This is the map's section 6, "Order and the parts that cross chunks", made to hold when one chunk runs alone (decision D4).

**The writer's files (F5, F6, F8).**
- `splits/F-N/` holds files for `record.py split`. Its `repoint.md` lists only the citations that move to a new part.
- `proposals.rewrite` holds whole row lines. `ledger-clarity/apply.py` already applies such a file, as `final.rewrite`.
- `proposals.add` holds new rows, each labelled `R-?k`.
- `repoint.md` lists the live lines outside FACTS, POSITIONS and the ledger. A finished report keeps its citation (`fortress-repo` `references/records.md`, the split steps).
- `proposals.md` says where each claim went, so that the check can find it.
- Each entry also gets its opening with its main limit. It feeds the third openings run, which the coordinator decided to add (answer 1). The entry itself keeps the opening without it.

**The roles' parts.**
- The assessor's `keep` is narrowed (F2).
- The checker gets two classes, coverage and rule, and judges a move at its destination (F4).
- The judge rules a merge, split, removal or move as one. This is the landing judge's rule of `7084adec1`, extended to the rows and repoints. The judge also writes `final.rewrite`, `final.add`, `final-splits/` and `final-repoint.md`.

### 3.2 The briefs' clauses

- **`assess.md`**: one paragraph. With `plan.md`, read `resort.md` and follow its "The assessor's part". This answers F2 and F3.
- **`writer.md`**: one sub-bullet under "Read first". With `plan.md`, follow `resort.md`; it replaces steps 4 and 10, and the 600 check does not apply. This answers F1 and F7.
- **`check.md`**: one bullet among the sources. A claim moved to its named destination, or cut by a rule, is no fidelity failure. The two classes, coverage and rule, join the others. This answers F4 and F5.
- **`fix.md`**: one step, 5, and the files to update. This follows from the check.
- **`judge.md`**: one paragraph that names "The judge's part" and asks the judge to count row lengths. This answers F3, F6 and F8.
- **`README.md`**: a section "The re-sort of FACTS":
  - how a chunk's `plan.md` is made, its head by hand and the map's lines by `map-lines.py`;
  - "After a chunk of the re-sort", six steps in order: new rows, row rewrites, the apply file, the splits, the repoints, then the checks and the openings' size.
  - Grounds: "Give a run only its arguments and the input files that its README names" (`references/record.md`, "The consolidation tools"), and F1.

### 3.3 The script, `record-clarity.js`: unchanged

No brief's change needs it:
- the receivers reach the writer, checker and judge through the assessor's `rewrite` list, which the script already passes on;
- the new files are written by the agents themselves;
- the writer stream's tools already allow `facts-extract.sh`, `git log`, `git grep` and `wc`.

`workflow-scenarios.js` on it: `node --check: exit 0`, and "the harness's parse: accepted as an async function body, its export made const". The rest of that checker is the batch script's: its rule against backticks and its scenarios. Those do not apply to this script, which uses template literals and ran on 2026-10-22 and 2026-11-24.

### 3.4 `postmortem-2026-11-24-record-regrowth/adjustments/record-batch/map-lines.py`: corrected

Two changes:
- It finds a claims file in the map's folder, or else in the folder of the map that the map's first source names. The refreshed `map.json` names the claims files of 94 entries in its own `evidence/`, and those of the other 254 in the folder of 2026-11-24.
- It prints each claim's fields beyond number, kind, subject and rows: the refreshed map's role, serves, fate and copies. These are the fields the rules turn on (`MAP.md`, "How the map takes in the roles").

Run on the refreshed map for the 30 entries of the chunk: no "not found", and each claim with its role and fate. Run on the map of 2026-11-24: the same output as before, with no claim fields. A second call replaces its section and does not add a second one. Its header says it also writes a re-sort `plan.md`.

### 3.5 `process-engineering/record-test/fill.py`: an openings mode

The rules of 2026-12-01 run the pilot's test with a reader given only the openings, once with a mark and once without. The coordinator's answer 1 adds a third run, with each opening's main limit. `--openings` fills each placeholder with the entry's opening and how to fetch the whole entry. `--mark` adds a mark where the body names an open row or the word "choice" (decision D10). `--limits FILE` takes the openings with their main limits.

Checks:
- with no flag, the output is byte for byte that of the old `fill.py` on the 2026-11-24 questions (`cmp`);
- each new mode ran on the 2026-12-03 questions;
- with `--mark`, 14 of the 15 old openings are marked, so on today's entries the mark says little. The rule test counted 24 of 38.

### 3.6 The pilot chunk and its plan

- **The chunk is "inference"** (`MAP.md`, section 6), 30 entries. The map chose it for its second round. It has eight kinds of case and the most merges: F-51 and F-55 into F-73, F-56 into F-87, F-143 into F-141, F-220 into F-285, F-243 and F-248 into F-242. It has four splits: F-73, F-141, F-144 and F-365. Its 3 claims out are F-73's claims 3 and 5 to F-408 and F-342, and F-365's claim 7 to F-65. Its 1 claim in is F-131's claims 9 and 10, to F-228. About 45 rows are named, and one subject has no owner: F-243's claims 3 and 5, "the library: AnyList and List".
- Scenarios 5 and 6 of 2026-11-24 rest on it. The 2026-11-24 trial ran it, so the two runs can be compared.
- **`resort-pilot-2026-12-03/evidence/inference/plan.md`** (113K characters):
  - its head names the receivers and the giver, each claim in the entry's own words. I checked these against the claims files and corrected my first draft of F-342's claim.
  - Since the map's base (`274357bd3`), the 34 entries involved changed only in row citations, and R-511 split into R-511 and R-1211 (a word diff of each).
  - The map's lines follow the head.
- **`resort-pilot-2026-12-03/runs.json`**: script `/home/user/fortress/explorations/coordinator/tools/record-clarity/record-clarity.js`; args `{ kind: 'facts', out: '/home/user/fortress/explorations/coordinator/resort-pilot-2026-12-03/evidence/', stream: 'resort-inference', chunks: [{ name: 'inference', entries: [the 30, in the map's order] }] }`.

### 3.7 The apply steps, tried

In a scratch worktree at `9bb5fda7b`, removed afterwards, a made-up chunk output went through the README's steps:
- a new row by label: "row 1237, in "2. Types: ...";
- a row rewrite: "row 510: rewritten (1176 characters)";
- `merge F-51 into F-73` with F-73's line citing `R-1237`;
- a split of F-144 with one repoint: "F-144: split; F-422 new; 1 pointer repointed, 302 kept".

Then: `record.py check --base HEAD`: "0 failures"; `ledger.py check`: "0 fail the template"; `ledger.py landing-check HEAD`: "no finding".

The trial showed that `record.py split`'s dry run lists every tracked line citing the entry, 303 for F-144 and most of them past reports. So the writer lists only the citations that move, and the README matches each one to the dry run by its words, since step 3 moves line numbers.

## 4. The test of decisions

**The folder** is `process-engineering/record-test/2026-12-03/`: `questions.md`, `key.md`, `brief-grader.md` and `README.md`.

**The scenarios.**
- Scenarios 5 and 6, and their key, are those of 2026-11-24, word for word. These are the scenarios that cover the chunk.
- The key notes that test's two known doubts on scenario 5: its (b) and its (c), from `pilot-workflow/test-losses.md`. It also notes that the re-sort cuts F-141 from R-589, so the hold lives in PLAN.
- The five new scenarios follow the same form. Each is a decision that a worker or the coordinator makes:
  - **13**: an unwritten `BIG MAX` in a library method; F-364 and F-285, with R-1015, R-1008 and P-78.
  - **14**: generic functions as values on both paths; F-367 and F-365, with R-1012, R-1020, R-1010 and R-1009.
  - **15**: his ask that both paths follow the dispatch paragraph; F-273 and F-173, with P-48, R-538, R-496 and PLAN phase 5.
  - **16**: a walk twin over mixed widths; F-137 and F-55, with R-509 (class `deliberate`), R-510 and R-511.
  - **17**: simplifying the reductions; F-242, F-248 and F-144, with P-151, R-744 and the load refusal at `Any`.
- **The key's facts were checked at source**: each row's text and workaround (`ledger.py show`); P-48, P-78, P-151, P-12 and P-74; PLAN's items for R-538, R-589 and R-716; the tests named (listing); `BIG MAX`'s declaration; `AssociativeReduction.simpleJoin`; and `Generator2.fss`'s comment on the explicit `distribute`. That last one corrected my first wording of scenario 17's (b).

**Coverage.** Fifteen of the chunk's entries are quoted, and five more are reached through merges and moves. Every scenario turns on a row's verdict whose description the re-sort sends to the row.

**The bar.**
1. The new copy's readers score at least the old copy's readers.
2. No lost point traces to a sentence that the chunk cut or moved out of the reader's reach.

**Two readers per copy.** In the tests of 2026-11-24, the six points that the new entries trailed traced to the readers, not the text. Readers differed as often on identical text as on changed text. The trace asked for "two fresh readers on copy p and two on copy q" (`test-losses.md`, "What would settle it").

**Cost.** The tests of 2026-11-24 are measured with `spend.py` on run `wf_61ddbef4-526`: copies 72K tokens, readers 142K and 158K, an Opus grader at `xhigh` 165K, 16 minutes. From that, here:
- about 0.7M to 0.9M tokens, and 30 to 45 minutes;
- about 0.45M with one reader per copy;
- about 1.2M with the three openings readers;
- a Fable grader counts three to four times as much against the limits.

The pilot run itself: the clarity run of 2026-11-24 on this chunk wrote 0.53M tokens in its agents and 0.23M in its writer stream, in 29 minutes (`wf_cdd27709-1ef` and the stream's sessions under `~/.claude/projects/-home-user-fortress-pilot/`). The re-sort writes all 30 entries, their rows and the receivers, so about 1M to 1.5M.

## 5. Decisions

- **D1**: the clarity workflow, run directly, rather than the unapproved batch draft. The evidence is in section 1. No decision of the curator covers the draft.
- **D2**: one rules file, `resort.md`, with one clause per brief, rather than the rules copied into four briefs. The plan says the briefs carry the rules, and one file keeps them from drifting apart.
- **D3**: `plan.md` from the draft's `map-lines.py`, corrected, rather than a new script or the Sonnet scout. Adjustment 15's scout clause is not taken: the assessor and writer read their sources themselves, as on 2026-10-22.
- **D4**: in a one-chunk pilot, the giving chunk's writer writes the receivers. The map's text has the taking chunk's writer add them, but only one chunk runs. A later chunk's `plan.md` head marks such parts as done (README, "Before the run", step 1).
- **D5**: a claim from a giver outside the chunk (F-131 to F-228) is added to the taking entry. The giver keeps it until its chunk runs, so it stands in two entries for a while. This is the map's order rule.
- **D6**: a split into a new entry goes through `record.py split`. A new entry made from claims of an entry that is merged away is written as `F-?1` in the apply file, because `split` needs an entry that stays.
- **D7**: a new row is labelled `R-?k` and cited by that label until `ledger.py add` numbers it.
- **D8**: two readers per copy (section 4). The night plan's T1 uses one.
- **D9**: the mark in the openings run is mechanical: an open row in the body, or the word "choice". No decision defines the mark. The curator "does not see how it applies" (the plan, "The openings").
- **D10**: the key of scenario 5 is kept word for word, with its known doubts noted rather than corrected. The rubric already scores both readings alike (`test-losses.md`).

## 6. The other points of a report

- **Defects**: none in the tree.
- **For FACTS**: none.
- **Commands**:
  - `python3 -I explorations/coordinator/postmortem-2026-11-24-record-regrowth/adjustments/record-batch/map-lines.py explorations/coordinator/sorting-map-2026-12-02/ PLAN.md F-n ...` writes a chunk's map lines.
  - `facts-extract.sh 'doc:explorations/coordinator/sorting-map-2026-12-02/MAP.md#8. What could not be settled@F-N'` and `'doc:explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md#F-N'` give one entry's open points and old findings.
  - `python3 explorations/coordinator/tools/spend.py 0 <workflow run folder>` gives a past run's tokens.
- **Questions for the curator**: none.
