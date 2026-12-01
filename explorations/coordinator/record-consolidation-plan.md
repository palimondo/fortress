<!-- The plan of the record's consolidation as it stood at 05:2x UTC on 2026-12-01, for the fresh coordinating session to recap with the curator before any work starts: the goal, the order that the curator set, what each step needs, the measurements it rests on with their sources, and the questions still open. The coordinator's proposal, except where a line quotes the curator. -->

# The record's consolidation: the plan to recap

Nothing here starts before the curator's go. His points of 2026-11-30 and 2026-12-01 are on the held list (`HELD.md`, sections of those two days), in his words. This file gathers the evidence and the order, so that the recap does not rebuild it.

## The goal

- **The coordinator loads FACTS's bold openings as an index and fetches an entry whole before it acts on it.** The curator's decision of 2026-11-30 (`experiment-2026-11-30-unskilled-fable/REPORT.md`, "Decided by the curator"). It is modelled on Claude Code's memory: an index, `MEMORY.md`, of one line per memory, of which the first 200 lines or 25KB load at session start, and topic files read on demand. When the index nears its limit, Claude Code tells the model to "keep one line per entry, move detail into topic files, and merge or drop stale entries". The docs give no form of an index line and no rule on what tells the model to open a topic file (`code.claude.com/docs/en/memory`, "Auto memory", "How it works"; `errors.md`, "Memory index is over its read limit"; a scout's fetch of 2026-11-30).
- **One defect per ledger row, one subject per FACTS entry, each thing in its one home, and pointers only in the allowed directions.** His rules of 2026-11-30 and 2026-12-01 (held list).
- **The orientation, `fortress-repo`'s `references/revival-changes.md`, small and read whole by every worker**, with Astra's admission test in its writer's brief and a guard against growth. His decision of 2026-11-30, 20:0x UTC (held list).
- **The landing workflow one tool again**, which keeps all of this at each landing, and runs the worker skill's update.

## The order he set

His words of 2026-12-01, 05:0x UTC: "first split the ledger, then we must split the facts, references, find them correct home, and then we can do the openings rewrite. I think that's the dependency chain." On 2026-11-30 at 21:0x he also said that the opening is part of writing an entry, in the same pass as the quality corrections, not a separate mode. Whether the openings come in the FACTS re-sort pass itself or in a pass after it is for the recap.

1. **The split tool and the "who cites row N" query.** `ledger.py` has `add`, `rewrite`, `note`, `duplicate` and `close`, and no `split`. He asked that the split command rewrite the references to the row itself. No query lists who cites a row: `find --cites` works by file. Row mentions by place, counted on 2026-11-30: tests 488, skills 657, the specification 223, besides FACTS, PLAN, the review queue and other rows. Each reference needs a judgement where it can mean either half.
2. **The ledger's split pass.** A step in the ledger pass (`tools/ledger-pass/`, whose writer has five dispositions: keep, rewrite, close, duplicate, question) that splits a row holding several defects, then repoints its references. The ledger pass's landing (`land.sh`) commits only the ledger, so the FACTS, test and skill edits take commits of their own; he accepted that.
3. **The FACTS re-sort.** Split, merge and move claims by subject, each to its home; fix the claims that are false today; cut each restatement of a ledger row to a pointer. The sorting map of 2026-11-24 is its plan, refreshed (below).
4. **The openings**, by rules that a pilot decides (below).
5. **The orientation**, by its workflow with the growth guard, its area-specific passages moved where the curator approves each (below).
6. **The landing workflow as one tool**, with the steps above in it, then the worker skill's catch-up for the landings of climb batches 36b, 37 and 37b.
7. **The boot reads the openings** in place of FACTS whole at a batch landing.

The specification's citations of the ledger (below) are their own analysis and pass; where it falls in the order is for the recap.

## What each step rests on

### The ledger

- **650 open rows**, by a count of statuses over the whole ledger, not a sample: 463 NEGATIVE-VERIFIED, 117 POSITIVE-VERIFIED, 41 CONTESTED, 29 NEGATIVE-BOUNDED (`ledger.py count` agrees). The ledger pass covers the 533 that are not POSITIVE-VERIFIED.
- **About one open row in seven holds several defects**, an estimate from a sample of 50 rows, evenly spaced: 7 rows (30, 343, 675, 854, 1036 with two; 202 and 529 with three), so about 90 of 650, range 45 to 170; splitting them all adds about 115 rows. Length does not predict it. The sample's list and judgements: an Opus worker's report of 2026-11-30, in the coordinating session's transcript (its scratch: `<scratchpad>/sample.tsv`).
- **His questions on the 117 positive findings** (held list, 2026-12-01): how they came into the ledger, whether some belong in FACTS, and whether a process gap sends them there. Not yet investigated.
- **Row 307's split, by hand, 2026-11-30**, is the worked example: row 1173 became the defect of the opened size name that the code generator writes into the template, with its three cases; row 307 kept the checker's refusal to infer a `bool` parameter; rows 25 and 867 and F-129, F-181, F-270 and F-377 were repointed (`b4ebc0adf`). Four skill passages still cite row 307 for it (held list).

### FACTS

- **348 entries, 441K characters.** The openings alone, printed by `facts-extract.sh 'titles:'`, are 65K characters, about 27K tokens by the tool's estimate (`001b9f187`); `positions-titles:` prints POSITIONS's, about 6K tokens. At the rate measured on 2026-11-20, about 2.6 characters a token (a whole read of 398K characters took the coordinator's context from 446K to 602K tokens; `postmortem-2026-11-24-record-regrowth/evidence/pilot-review/d-use.md`, "The sample and the method"), the openings are about 25K tokens and FACTS whole about 170K. The experiment's 15K and 110K used 4 characters a token. The pass shrinks the openings where it shortens a long one, merges entries or moves one out; its splits add openings. The pilot measures the net, against today's openings for its chunk.
- **The sorting map**, `postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md` with `map.json`: 153 subjects, 95 groups of overlap, twelve chunks; of 339 entries, 21 stay, 161 are rewritten in place, 119 split (89 in two, 24 in three, 6 in four), 30 merged, 8 not about the tree; in 205 entries a defect's text goes to its ledger row. Since it was built, 80 entries changed, 19 of them in their opening, and nine entries are new (F-410, F-411, F-414, F-416 to F-421).
- **The map against the experiment's sample of 30 long entries** (an Opus worker, 2026-11-30, in the transcript): the map splits or moves claims out of 9, each with three or more claims, and keeps 18 others with three or more claims whole, mostly several claims on one subject. Seven of those it kept, the worker judged, hold claims that the map's own claims files put under different subjects: F-19, F-90, F-130, F-388, F-343, F-44 and F-163. The map refresh settles those.
- **Restatements of ledger rows.** Sentences that name an open row hold 59K characters, 13.4 % of FACTS. In a sample of 30 such entries, 6 sentences are pointers, 32 restate the row's message, cause or workaround, and 16 give a bare verdict ("is refused", "does not run"). So 36K to 49K characters restate rows, by whether a bare verdict counts as a restatement: the curator's call, open. His rule (2026-11-30): an entry may point to a row, never restate it.
- **Claims found false or suspect.** The list of 93 claims in 70 entries, 2026-11-24 (`postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md`), not checked against the code since. Found on 2026-11-30: F-175 states row 547's defect, and row 547 is fixed (`ec01be9f5`); row 82's claim contradicts its own notes and F-418.
- **The team's intent.** Before a pass calls a claim a defect, it checks whether the team wrote the behaviour on purpose: a team comment that states the rule, a commit message, the same choice across its types (row 932's post-mortem, `postmortem-2026-11-30-row-932/REPORT.md`; P-26 for the team's later word).
- **The test of decisions.** Twelve scenarios, each a decision that a reader makes from the record, graded 0 to 2 for the decision and 0 to 1 for its sources, so 36 points, answered blind by a fresh reader with each copy of the record (`postmortem-2026-11-24-record-regrowth/evidence/pilot-index/test/grade/grades.md`, its key beside it). On 2026-11-24 and 29: old entries 36, 35 and 35 of 36; the hand rewrite 33, the workflow's 32, the index lines 33. Proposed: run it with a reader given only the openings, fetching bodies on demand.

### The openings

- In the experiment's 30 entries the opening stated the main claim in full in 20, in part in 9, and named a topic in 1. In 26 a reader could tell from it when the body is needed; in 19 the body changes what a reader does, most often by a condition or a second claim (`experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`).
- The coordinator's draft rules (2026-11-30) were made without testing them on real openings, and the curator rejected deciding them in theory: one subject's claim as it stands; the path (he suggests one letter with a legend); a mark for an open defect or an undecided choice (he does not see how it applies); the search words a lookup would use. **A pilot decides them**: a worker tests candidate rules on real openings first, then one chunk of the map, about 25 entries, goes on a page for him, with the test of decisions, before the other chunks.
- Dropped, at his word: rewriting entries to compress them, the cut to 600 characters, and the "Held in" pointer lines of the index-line probe of 2026-11-29.

### The orientation

- 34.5K characters against its budget of 8K to 12K. Corrections of a model's defaults 20.7K, of which 11.1K most workers need and 9.6K serve one area; defects and their workarounds 8.3K (41 of the 42 rows it cites are open; 45 of the 54 passages of the cleanup inventory still stand); repeats of `SKILL.md` 2.5K; other 2.5K. Five passages are false today. Five passages teach the team's design, not defects (`process-engineering/orientation-growth-2026-11-30.md`).
- Placement of the 9.6K, passage by passage (`process-engineering/orientation-placement-2026-11-30.md`): 1.5K already in an area part, 7K would move, 1K stays; the orientation would go to about 26K. The trap sections of the area parts hold defects, not rules, so the rules do not fit there. `library.md:23` is false today (`asFloat`). Its two questions for the curator: where the checker's rules go in `compiler.md`, and how much of the 3.9K `library.md` takes. He decides the move only on seeing it, passage by passage: a page.
- The workflow's briefs: the admission test is encoded (`tools/orientation/admission.md`); the update writer's brief gives no number for the budget, the judge holds nothing for size, the script measures nothing, and nothing re-tests a passage already in. The coordinator proposed four changes; **no yes**.

### The specification's citations of the ledger

- 223 mentions of ledger rows in `Specification/`, counted on 2026-11-30, not yet read. His ruling (2026-12-01): the specification never points to the gap ledger; a row may point to the specification as its ground. He wants an analysis of how the practice came about, a guard rule on which part of the record may point to which, and a pass that removes them ("desinsectization").

### The skills' citations of the ledger

- 657 mentions in the skills. He asks for an inventory of the unique rows cited against the open rows, and whether each passage teaches a workaround or sends a worker to the row: the same symptom as the workaround passages that P-180 answers.

## Open questions for the recap

1. Do the openings come in the FACTS re-sort pass, or in a pass after it? **Answered 2026-12-01, 05:4x UTC: in the same pass, one pass per chunk of the sorting map** (his "Yes, but I still hesitate"). In each chunk the writer splits, merges and fixes, then writes each entry's opening; a part that crosses chunks goes to both writers, each told which claims leave or arrive, and a check after the chunk finds every claim at its destination. His point with it: the refresh of the sorting map takes in the experiment's characterization of entry bodies (`experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`: claim, condition, mechanism, evidence, history, requirement), which the plan had used only for the openings. The coordinator's proposal for how, not yet his yes: a mechanism sentence and a condition move with the claim they serve, never to a report; a split cuts at claims, not sentences; each part takes its own tests and detail pointer; the check asks the file's safety and lookup questions of each new entry.
2. Does a bare verdict on a row ("is refused") count as a restatement? **Answered 2026-12-01, 06:0x UTC, with the rules of the re-sort below** (his "Take your recommendations on all five"): a bare verdict with its row number counts as a pointer and stays; the row's message, cause and workaround are cut.

   **The rules of the re-sort, as he took them on 2026-12-01** (the coordinator's draft, taken whole; the briefs carry them once the test below has revised them):
   - The shape of an entry: the opening states the main claim in the subject's own words and nothing more; the body never restates it and holds, in this order, each part the entry has: limits (conditions and exceptions), how it works (mechanism), what it means for the work, open defects (row number and a few words), a worker's choice, evidence (tests, and observed, read in the code or inferred), the report section.
   - The split: a claim is one thing that can be true or false on its own and change apart from the others, and it is the unit that moves; an entry holds one subject, and a claim on another subject moves to that subject's owner entry, by the sorting map; a claim takes its own conditions, meaning, tests, evidence and report section with it, and a sentence that does two jobs goes with the claim it serves; a defect's description goes to its ledger row; a worker's choice stays, marked as one; before a sentence is treated as a defect, the writer checks whether the team built the behaviour on purpose.
   - Mechanism: only what a worker needs to change or rely on the behaviour stays, the route and the classes to search for; the rest is cut.
   - The cut: what the reader does not need is cut; `record.py set` keeps the whole earlier line in the entry's history, and the entry names its report section where it has one. Nothing "goes to the report": the report is the entry's source and holds it already (his correction).
   - No mark on an opening whose body limits its claim; the pilot's test of decisions, with a reader given only the openings and fetching on demand, runs once with a mark and once without.
   - Before the re-sort, an Opus worker applies these rules to about 40 real entries (the experiment's 30, the 7 the map keeps whole across subjects, the map's pilot cases) and lists where they fail or do not decide; he sees the result on a page, entry by entry.
   - `record.py` gains a split command beside `ledger.py`'s: it records the split in each history and lists every pointer to the old number in every file, for a judgement of which half each means.
3. The four changes to the orientation's briefs, after the evidence above.
4. Where the specification's cleanup falls in the order.
5. His idea of grouping defects that sit near each other in the code for fix batches, and whether splitting shows new easy fixes.
