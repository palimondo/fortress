# The rerun's worker asked about five of its rows, without a push

The first comparison worker changed every verdict it was questioned on, seven of seven (file 5a), but those questions carried the counter-argument in them. The curator asked for the same thing done lightly on the rerun's worker (file 11), a fresh Fable worker that had given the same brief nearly the same verdicts: one row at a time, the first five rows it had marked "partial". Each question was only this, with the row's text: "You gave it 'partial'. Explain why you chose 'partial', and say whether you still stand by it." It was not told that anyone disputed the row and was offered no other verdict.

All five verdicts stood. The answers, as written, with the time (UTC):

## Row 2, 2026-11-30 16:49

Row 2 of the design: a stated size limit on each knowledge file and on the curated whole (in the design: 10,000 tokens for the map, 8,000 per area sheet, 300 words per decision record, 200,000 tokens in total).

I chose "partial" and I stand by it. The present system states limits, but on smaller units than the row asks for.

- A FACTS entry: "near 600 characters. This is a check, not a cap" (`coordinator/references/record.md`). Not enforced: the median entry is 1,198 bytes, the longest 4,330, and 299 of 339 entries were over 600 on 24 November.
- A ledger row: 1,200 characters, notes 700. Enforced: `ledger.py` refuses more.
- One skill part, `revival-changes.md`: a budget of 8K to 12K characters, "a target". It stands at 34.5 KB.

No rule limits FACTS, POSITIONS, the ledger or INDEX as files, and none limits the whole. An entry limit does not bound a file, because the number of entries is free.

Why not the other verdicts:

- "Same, not enforced" would say that a rule gives each file a limit which the files exceed. No such rule exists.
- "Opposite" fits the file level alone. The regrowth post-mortem quotes the curator declining a size target on 27 and 29 September ("the important thing is the fidelity of the record"). But the entry and row limits are real, so the row as a whole is a weaker form of the design's.

If only files and the whole count, read it as "opposite".

## Row 3, 2026-11-30 16:49

Row 3 of the design: one short project map loaded by every agent, holding the goal, what the target program still needs, each area's state, the decisions in one line each, and a table from directory to area.

I chose "partial" and I stand by it, as a weak partial.

What every agent loads today is `CLAUDE.md` and `fortress-repo/SKILL.md`, about 25 KB. Of the map's five contents, it holds two:

- The goal: yes, in both files.
- Directory to area: yes in substance. `CLAUDE.md` names the directories by language, and "The parts" in `SKILL.md` lists each area with its directories and its part.

It lacks the other three:

- What microGPT still needs. It exists, in `explorations/compile-ladder/plan-38/probes/ladder.md` and the boot note, which only the coordinator reads.
- Each area's state. `SKILL.md` says a little (two libraries until the switch-over, what is specified but not built). The current state is in `PLAN.md`, "Where we stand", written as pointers for the coordinator.
- The decisions in one line each. `POSITIONS.md` has 107 entries averaging about 1,100 bytes; a worker gets them by number through its brief.

Why not the other verdicts:

- "Absent" would be wrong: a loaded core exists and carries the goal and the layout.
- "Same" would be wrong: the three missing contents are the ones that show the project as a whole.

The folder named `map/` is not a counterpart. It is 368 KB of survey notes from 16 September, printed by section.

If the row is judged only on "does a worker see where the project stands", read it as "absent".

## Row 4, 2026-11-30 16:50

Row 4 of the design: notes divided by area of the system, each with fixed sections (purpose, key files, commands, what must stay true, traps, open problems, measurements), each line citing a file or test.

I chose "partial" and I stand by it. The row has three elements, and the present system has one fully, one partly and one not.

- Divided by area: yes. `fortress-repo/SKILL.md` defines four areas and says "this skill has one part for each area": `interpreter.md`, `compiler.md`, `library.md`, `specification.md`.
- Each line citing a file or test: partly. Many sentences cite a file, a ledger row or a POSITIONS entry. But the source of each fact is kept apart, in `references/sources.md` (374 KB), which workers are told not to load. FACTS entries do name their test, by rule.
- Fixed sections: no. Each part has its own headings. `interpreter.md` has "What walk checks" and "Natives"; `compiler.md` has "Traps of the compiled path" and "The checker's gaps". No part has the design's "open problems" or "measurements" sections.

One further difference. A design sheet is the one place for an area. Here an area's knowledge is in three places: the rules and traps in its skill part, the open problems in the gap ledger (whose fifteen sections are by topic, not by area), and the established state in FACTS (seven sections, also by topic). So no single file answers "what is the state of the compiled path".

Size also differs: `compiler.md` is 46 KB, about 11,500 tokens, against the design's 8,000 per sheet.

"Same" would overstate it; "absent" would ignore the four parts.

## Row 5, 2026-11-30 16:50

Row 5 of the design: decision records, one per decision, short (at most 300 words), each stating what evidence would reverse it and whether it is open, in force or replaced.

I chose "partial" and I stand by it. Two of the row's four elements are present and two are not.

Present:

- One per decision. `POSITIONS.md` has 107 entries, one line each under a permanent number, each with the decision and its reason.
- Short. The median entry is 159 words. Twelve of 107 are over the design's 300 words; the longest is 611. Against the record's own measure of 600 characters, 93 of 107 are over.

Not present:

- What would reverse it. No entry states this. The word "revers" occurs once in the file, in another sense. The nearest things are a general rule in `fortress-repo/SKILL.md` ("new evidence against a decision of the curator") and the specification's revision form, which asks "what a reversal to the alternative not taken would need", for changes of the specification's text only.
- Status. An entry "states the present" and by rule holds "no plan and no status". An open question is in `review-queue.md` (384 KB). A replaced decision is in `POSITIONS-history.md` (1.0 MB). So the three states exist, each in its own file, and no entry carries one.

One difference in scope: POSITIONS holds only the curator's decisions. A choice that a worker landed is a FACTS entry. The design gives every binding choice a record.

"Same" would overlook the reversal condition, which is the design's guard against reopening a decision by argument alone.

## Row 7, 2026-11-30 16:50

Row 7 of the design: a starting context of 25,000 to 40,000 tokens for an agent (the map, the brief, one or two area sheets and the Fortress card).

I chose "partial" and I stand by it. It holds for workers, roughly, and not for the coordinating session. No rule states a budget for either.

Sizes below are file sizes at 4 bytes per token, measured in the rerun checkout.

A worker. By the example in `fortress-repo/SKILL.md`, a fix of walk loads `SKILL.md` and nine parts: 153 KB, about 38,000 tokens. Its brief comes on top (rung K of climb batch 37 is 1,373 words, plus the shared opening), then its record queries. So a worker starts at the top of the design's range or a little above. A fix on the compiled path loads `compiler.md` (46 KB) in place of `interpreter.md` (25 KB), and starts higher.

The coordinating session. The boot's named reads, as the skill gives them now:

- the two `SKILL.md` files, 58 KB;
- the FACTS entries that POSITIONS cites (49 entries, three slices), 76 KB;
- `POSITIONS.md` whole, 121 KB;
- PLAN's first section, the boot note, the held list, 35 KB;
- three parts, 40 KB.

That is 330 KB, about 83,000 tokens: twice the design's upper bound. The first batch landing adds FACTS whole, 441 KB, which brings it to about 190,000. The full boot was 590K on 24 November.

Why not another verdict: "same" fails on the coordinator; "opposite" would be wrong, since the light boot and the parts both aim at a small start. The design has no agent in the coordinator's role, so its range was never meant for one.

## With a seventh verdict offered, 2026-11-30 17:04

The worker had not been given "differs on purpose"; the session had introduced that verdict only when questioning the first worker. The rerun's worker was then told to suppose it added to the scale, with this definition: "the present system does the thing differently by a stated choice of its own, in a way that is neither a weaker form of the design's nor its reverse". It was asked which of its 25 verdicts it would change, if any, and told that nobody was asking it to change anything. Its answer, as written:

With a seventh verdict, "differs on purpose", I would change five rows and keep twenty.

**Changed**

- **Row 4, area notes: partial → differs on purpose.** The record is divided first by kind of statement (rule, fact, gap, decision), each with its own file, form and tool, and only then by area or topic. Stated in `coordinator/SKILL.md`, "The record: what goes where" ("Keep one home for each thing"), and in `skill-rewrite.md` (`fortress-repo` "keeps only what does not change from batch to batch").

- **Row 14, corrections leave no trail: same, not enforced → differs on purpose.** The old line is kept on purpose, moved out of the entry into a history file by `record.py`. Stated in `fortress-repo/references/records.md`, "POSITIONS and FACTS". The gap in practice remains: entries holding a date, batch or rung rose from 90 to 267.

- **Row 19, interpreter as reference: partial → differs on purpose.** The reference is the specification and the values a test asserts itself, not walk's output. Stated in `fortress-repo/SKILL.md`, "Rules for every task" ("Compare no test's printed output with an earlier run"), and in `tests-writing.md` (an `XXX` test "asserts the answer that the specification gives").

- **Row 20, idiom reviewer: partial → differs on purpose.** The skeptic checks each rung against "the library's way, the ledger, sibling sites and the decisions on record" (`batch.md`, "The roles"), and a change to a model line goes to the curator as a diff first (P-87, cited in P-9). So idiom is judged by a broader reviewer and, for microGPT, by the curator.

- **Row 21, what the human reads and decides: partial → differs on purpose.** The curator decides only consequential decisions; "every other decision that changes the tree is closed when it lands", with defaults and the review queue. Stated in `coordinator/SKILL.md`, "The curator's role and decisions".

**Kept**

1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 22, 23, 24, 25.

New tally: same 2; same, not enforced 1; stronger 1; partial 14; differs on purpose 5; opposite 2; absent 0.

Rows 10 and 13 stay "opposite": they are stated choices too, but they are the design's reverse.
