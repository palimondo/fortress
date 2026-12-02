# The present organization against the clean-run design

## Verdict on the claim

Not in substance. The present system shares the design's aims and several of its mechanisms: one home for each thing, facts tied to tests, a ledger of known failures, a worktree for each task, a tool that fetches slices. Of the 25 elements I judge 2 the same, 1 stronger, 1 the same but not enforced, 19 partial and 2 the opposite. The parts that differ are the ones the design relies on to stay small and to show every agent the whole project: caps on files, deletion, reports kept out of the tree, an archive off `main`, and one short map.

## The 25 rows

An asterisk marks a row judged without a skill part that I was told not to read.

| # | Verdict | Counterpart | Difference |
|---|---|---|---|
| 1 | partial | `fortress-repo` SKILL.md, "The parts"; `records.md`, "Reading the record"; the history files | A worker has three layers, but the second is fetched by number or title, not by area, and the archive stays on `main`. The coordinator's first layer is not small. |
| 2 | partial | coordinator `record.md`, "What an entry is"; `records.md`, "The gap ledger" | Limits are per entry (600 characters) and per ledger row (1,200). No file and no whole has one. |
| 3 | partial | CLAUDE.md; `fortress-repo` SKILL.md; PLAN, "Where we stand"; `map/` | Every agent gets the goal and how the system works. Where the project stands, the path to microGPT and the decisions reach only the coordinator. |
| 4 | partial* | `fortress-repo` parts for the four areas; FACTS's seven sections | Area parts exist, and FACTS is sectioned by topic. One FACTS section holds 151 entries, too large to load as a sheet. |
| 5 | partial | POSITIONS.md; `record.md`, "What an entry is"; `review-queue.md` | One entry per decision, with its reason. No entry says what would reverse it, and status is kept out on purpose. |
| 6 | same* | Gap ledger and the `XXX` tests; `records.md`, "The gap ledger" | Same use, checked by `ledger.py`. A row covers any gap, runs to 1,200 characters, and stays after its fix. |
| 7 | partial* | `fortress-repo` SKILL.md, "The parts"; coordinator SKILL.md, "The boot" | No number is stated. By file size a worker loads about 45K to 60K tokens of skill; the coordinator boots at 62K to 430K. |
| 8 | partial | `delegating.md`, "What a brief holds"; `CLIMB-BATCH-N.md`, section 4 | Rung briefs have recurring parts, the test among them, but no length limit. The sampled one is about four times the design's. |
| 9 | partial | `batch.md` (rung, worktree, `wip/` branch); coordinator SKILL.md, "The boot" | A rung has its own worker, worktree and branch, but carries several rows. No session stops on tokens; the coordinator is compacted by design. |
| 10 | opposite | `records.md`, "What every report holds" and "Writing to the record"; INDEX.md; BOOT.md; HELD.md | Reports are kept in the tree on purpose: each FACTS entry points to a report section for its detail. |
| 11 | same, not enforced | `record.md`, "Reading and writing" (`record.py check`) | The check runs before commits but only reports. 311 of 349 FACTS entries exceed 600 characters; the median is twice that. |
| 12 | partial | `fortress-repo` SKILL.md, "Rules for every task"; `record.md` | The test comes first, but beside the entry, the report and the ledger row, not instead of them. |
| 13 | opposite | `record.md`, "A consolidation"; `ledger.py close`; the history files | The recheck rewords and has no disposition that deletes. Fixed rows are marked FIXED and stay. |
| 14 | partial | `records.md`, "POSITIONS and FACTS"; `record.py set` | The live entry is rewritten in place with no correction note. The old line is kept on purpose in the history file. |
| 15 | partial | INDEX.md; `record.md`, "A consolidation"; `evidence/` folders | A one-line index exists, and consolidations run repeatedly. Nothing leaves `main`. |
| 16 | partial* | CLAUDE.md; `fortress-repo` SKILL.md, "Fortress as a language"; `revival-changes.md`; orientation `admission.md` | Same purpose, loaded by every worker. It is prose keyed to known languages, not wrong form, right form and test. |
| 17 | partial* | `fortress-repo` SKILL.md, "Rules for every task"; `batch.md`, "The roles" | The rule to follow the library's way exists and is reviewed. I found no index by construct. |
| 18 | partial* | `facts-extract.sh 'doc:'` on `.tex` chapters; `map/spec-to-implementation.md`; `research/extracts/` | Specification sections print on demand, and ten paper and talk extracts exist. I found no generated index of library declarations. |
| 19 | partial* | `fortress-repo` SKILL.md, "How a program runs" and "Rules for every task" | Both paths are run in named cases only. The reference is the assertions inside the test, not walk's output. |
| 20 | stronger | `batch.md`, "The roles" and "The landing", step 3 | Every rung gets a skeptic who checks the library's way, then two more reviews. None reviews idiom only. |
| 21 | partial | coordinator SKILL.md, "Talking to the curator" and "The curator's role and decisions" | Far more protocol, but no reading budget and no table of tests per task. The curator decides only what is consequential. |
| 22 | partial | POSITIONS, "The one library and the compiled checker"; `batch.md`, "The checker count and the distance" | The decision is in force and its measure is reported at every gate. No written condition would reverse it. |
| 23 | partial | `records.md`; coordinator SKILL.md (sorting findings); `record.md` (six questions) | Rules place a finding by its kind, across three files. A finding usually gets several homes, and no rule covers a full one. |
| 24 | partial | `record.md`, "A consolidation" (the quiz); `skill-rewrite.md`; `analysis.md` | A quiz and cold reads exist. Seeded traps and paired tasks do not; `analysis.md` says "Design no elaborate evaluation". |
| 25 | same* | `climb-batch-workflow.md`; `delegating.md`, "The Workflow tool" | The same number, two. It is the tool's limit for each run, not a project rule. |

## Notes on the rows

**Rows 2 and 11, size.** The only limit on FACTS and POSITIONS is `record.md`'s "Keep an entry near 600 characters. This is a check, not a cap". `record.py` says of it "reported, never refused".

- FACTS: 311 of 349 entries are over 600 characters, and 174 are over 1,200.
- POSITIONS: 93 of 108 are over 600; the mean is 1,114.
- The ledger row is the one enforced cap: `ledger.py` refuses a row over 1,200 characters.
- No file has a limit. INDEX is 404 KB, PLAN 287 KB, the review queue 384 KB, the ledger 908 KB.
- The project found this itself. `postmortem-2026-11-24-record-regrowth/REPORT.md` says: "No rule on length was enforced: the checks print lists, the one hold covers only growth, and no stage had the job of cutting."

**Row 3, the map.** Three things each hold a piece of the design's map.

- The skill core tells every agent how the system works: 23 KB, stable, with no state.
- PLAN's "Where we stand" is 6.5 KB. Only the coordinator reads it, at boot.
- The territory map under `map/` is 368 KB in seven files, assembled on 16 September. The planner draws each rung's mission briefing from it.
- `batch.md` says of that briefing: "By the brief's order, none reads it in its first turn." So the landing review measures how many agents read it at all.

No file gives each area's state in a paragraph and each decision in one line.

**Row 5, decisions.** A POSITIONS entry holds the decision, the reason, where it applies and what it requires. That is close to the design's record.

- It lacks the evidence that would reverse the decision. No entry contains "would reverse" or "reopen".
- `record.md` forbids status in an entry: "It holds no plan and no status". Open questions live in the review queue (98 numbered items), and replaced decisions in `POSITIONS-history.md` (1.0 MB).
- The design's map carries each decision in 25 words. Here the only form of a decision is its entry, about 170 words, so the coordinator reads POSITIONS whole at every boot.

**Row 7, the start.** These are sizes of files, not measurements of sessions.

- The skill's own example, a fix of walk, names eight parts. With the core that is about 150 KB, or 45K to 50K tokens. A compiler task is nearer 60K. The brief and the record slices come on top.
- For the coordinator, `postmortem-2026-11-16-light-boot/ANALYSIS.md` gives a median light boot of 62K tokens and a full boot of about 430K.
- The same file says the first call after a compaction already holds a median of 120K.
- The boot's step 1 today prints three slices of about 28 KB each, plus POSITIONS at 121 KB.

**Rows 8 and 9, the brief and the task.** I sampled rung K of `CLIMB-BATCH-37.md`.

- Its brief is 9.4 KB, with a 3.1 KB manifest entry.
- Its parts recur across rungs: the mission, the decisions it builds, what to build with each test, rows, files, reserved points, points to report.
- It carries seven ledger rows in one worktree. The design gives one task to one session.
- The batch record that holds it is 170 KB.

**Row 10, reports.** This is the plainest reversal. The design's report is 300 words and leaves the tree. Here `records.md` has the entry "Point the entry to that section, by your report's file and the section's heading", so FACTS depends on the reports staying. `explorations/` holds 3,377 Markdown files, and INDEX has 712 lines.

**Rows 13 and 14, deletion and trails.**

- The consolidation's dispositions are keep, reword, reorganize and investigate. There is no "delete".
- Three FACTS entries were removed since 22 October.
- The ledger holds 1,171 rows. 523 are closed (488 FIXED, 28 DUPLICATE, 7 RETIRED) and stay, since "A row keeps its number for good".
- The live files are clean of trails. One FACTS line says "corrected" or "superseded", and 13 carry a date.
- The trail is kept beside them on purpose: four history files of 2.8, 2.7, 1.7 and 1.0 MB. The coordinator skill requires reading an entry's history "before any claim about the entry's reasons".

**Row 16, the card.** The orientation workflow admits an entry by "the wrong default, the correction, the mistake it prevents". That is the design's rule for a card entry, without the test as the example. Its README gives a budget of 8K to 12K characters; `revival-changes.md` is 34.5 KB. I could not tell whether the budget is for the file or for a section.

**Row 19, checking.** F-185's title says "no test compares the two paths on one program". The skill also forbids comparing printed outputs. That is a chosen difference: correctness lives in the test's assertions.

**Row 23, placing a finding.** Take a defect that a rung fixes. Under the design's question 1 it writes nothing. Here it gets a test, a ledger row closed as FIXED, a report section, often a FACTS entry under "Landed semantics" (100 entries), and possibly a line of the skill through the orientation workflow.

## What the present system has that the design has no place for

1. **The coordinating session as a standing role**, with its boot, boot note and held list. It carries the project's state across compactions.
2. **The protocol for the curator's decisions**: the test for consequential, the three ways, the ask's form, defaults, the go and the hold. It lets work land without waiting, and still brings each decision to the curator.
3. **The rules for deciding a fork from the team's evidence**: the three principles, the nine steps, the weight of a text's provenance. The design records decisions but does not say how to make them.
4. **The batch machinery**: rungs, skeptics, judges, the gather, the merged-diff review, the gate, the commit stage, reserved points. It lands many changes at once with independent checks.
5. **History files with provenance, and the checks of the curator's words** (the mining workflow, the reminder hook). They keep an agent's summary from standing as the curator's decision.
6. **Permanent numbers and pointers between entries**, with the tools that read and write them. A brief can cite a fact in a few characters.
7. **Model tiers**: which model writes what, the model check, the Fable limits. They guard the record's register and the spend.
8. **The skill's upkeep**: the skill writer, cold reads, the lint, `sources.md`, the pages of changes. They let rules change without the curator reading each one first.
9. **The curator's medium**: the phone, Speak, pages with Select buttons, the register, the profile, quiet times.
10. **Process engineering and post-mortems**: spend counts, the transcript backup, archaeology. They find why something went wrong.
11. **Surviving the platform**: process stops, check-ins, the git-check switch, a lost container.
12. **Authorship and credit rules**: the lineage, the authorship map, no credit for the revival.

## Differences that bear on the two problems

### The record a session loads has passed 500,000 tokens

- **Nothing must give way when something is added.** The design's caps force a removal or a merge for each addition. Here the one size rule prints a list. The regrowth post-mortem reached the same finding.
- **An entry is asked to do more.** `record.md` wants an entry that "lets a worker or you act right without opening the report". So it carries conditions, exceptions, evidence and pointers. The design's line is 25 to 60 words and leans on a test or a file. New entries arrive at about 1,700 bytes.
- **Fixed things are written down.** The design writes nothing for a change that made a finding untrue. Here each landed decision goes into FACTS, so FACTS grows with every batch even when the tree gets simpler.
- **Nothing is deleted.** Numbers are permanent, closed rows stay, and removal is rare.
- **Decisions have no short form.** The design's 107 decisions would take about 4K tokens in the map. Here they take about 30K, plus about 21K for the facts they cite, at every boot.
- **Whole-file reads are in the rules.** The boot reads POSITIONS whole. The first batch landing reads FACTS whole. The full boot reads FACTS and INDEX whole. The design has no moment when anything beyond the map is read whole.
- **Reports must stay, so INDEX grows.** The design keeps its index out of every load. The present rule says the same of INDEX, but the full boot still reads it.

### An agent started without the record never sees the whole project

- **No file is the whole in small.** The skill core says how a program runs, not where the revival stands. PLAN's first section and the revival page do say it, but no worker loads them.
- **A worker sees the decisions that its brief names.** `delegating.md` gives a worker "the entries that it needs, by number". With the design's map, the agent asks for itself whether its plan has been ruled out. Here the worker has `positions:WORDS`, which reads titles only.
- **The record is not addressed by area.** A worker on the checker has no sheet of what must stay true, the traps and the open problems. The nearest things are `compiler.md` (46 KB, stable knowledge) and a FACTS section of 151 entries.
- **The whole picture lives in the coordinator's context.** The boot rebuilds it at 62K to 430K tokens, and a compaction loses it again. The design puts it in one file of 10,000 tokens that the human approves line by line.
- **The briefing built for this goes unread at the start.** The mission briefing comes from a 368 KB survey of September. The landing review still has to count how many agents read it.
