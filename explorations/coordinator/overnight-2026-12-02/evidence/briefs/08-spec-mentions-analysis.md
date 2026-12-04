<!-- The brief of the Opus worker that analyses how the specification came to cite gap-ledger rows, from the scout's evidence, and drafts a guard rule on which part of the record may point to which. -->

# The specification's mentions of ledger rows: the analysis and a guard rule

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort high. You write an analysis and a draft; you change no rule, skill or specification file.

## The problem

The specification's LaTeX sources (`Specification/`) mentioned gap-ledger rows in 223 places on 2026-11-30. The curator's ruling of 2026-12-01, held list, the 05:0x item: "That is horrifying." The specification must never point to the gap ledger; a ledger row may point to the specification as the ground of its defect, never the other way; "no bug mentions in specs". He wants:

1. an analysis of how the practice emerged;
2. a guard rule on the direction of pointers between the record's parts: which part may point to which;
3. later, a pass that cleans the specification. Not tonight: say only what that pass would face, by the kinds of mention.

A Sonnet scout fetched the evidence: `/home/user/fortress/tmp/overnight/spec-scout/mentions.tsv` (each mention, its construct and the commit that wrote it) and `sources.md` (the earliest commits, and every passage of the skills and briefs that asked for, allowed or showed such a mention). Take its facts as found; check a fact at its source only where your conclusion rests on it alone.

## The guard rule

The rule covers every part of the record and of the tree that points to another: the specification, the gap ledger, FACTS, POSITIONS, PLAN, the review queue, the held list, INDEX, the reports under `explorations/`, the skills and the tests. Start from the rules that exist, and keep what works:

- the `coordinator` skill's `SKILL.md`, "The record: what goes where", "Keep one home for each thing, and point to it from elsewhere";
- its `references/record.md`, "What an entry is", on the pointers that an entry may hold;
- `fortress-repo`'s `references/records.md`, "POSITIONS and FACTS" and "The gap ledger";
- the goal "pointers only in the allowed directions" in `explorations/coordinator/record-consolidation-plan.md`, "The goal";
- the place where a check could run: `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md` names `ledger.py landing-check` as the nearest step to this rule.

For each direction that the rule forbids, give the failure on record that it prevents. Where no failure is on record, say so. The draft is the coordinator's proposal for the curator, in the words that a skill would hold, and names where it would go. A rule in the `coordinator` skill's section "The curator's role and decisions" waits for his yes to its exact words.

## Output

`explorations/coordinator/process-engineering/row-mentions-2026-12-02/spec.md`, with an INDEX line: how the practice emerged, with the commits and passages that carry it; the draft guard rule, marked as the coordinator's proposal; what the cleanup pass would face, by kind of mention; your decisions; the questions for the curator, in the form of `fortress-repo`'s `references/records.md`. Copy the scout's two files into `evidence/` beside it as `spec-mentions.tsv` and `spec-sources.md`. Commit them with the INDEX line, and push.

## Your final message

The report's path and commit; how the practice emerged, in three lines; the draft rule, whole; the questions for the curator, one line each.
