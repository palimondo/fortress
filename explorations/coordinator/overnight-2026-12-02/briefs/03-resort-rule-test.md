<!-- The brief of the Opus worker that applies the FACTS re-sort's rules, as the curator took them on 2026-12-01, to about 40 real entries, tries candidate rules for the one-line openings, and publishes the result as a page for the curator, entry by entry. -->

# The re-sort's rules, tested on real entries

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort xhigh. You write drafts, a report and a page; you write nothing to FACTS, POSITIONS or the gap ledger.

## The problem

FACTS (`explorations/coordinator/FACTS.md`, 348 entries) is to be re-sorted: each entry one subject, each claim in its one home, a defect's description in its ledger row. The rules of the re-sort are the coordinator's draft, which the curator took whole on 2026-12-01: `explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 2, the bullets under "The rules of the re-sort, as he took them on 2026-12-01" (the shape of an entry, the split, mechanism, the cut, no mark on an opening, the test before the re-sort). Read question 1 and "The openings" in the same file too. The rules were written without being tried. Before the re-sort, he wants them applied to about 40 real entries, and to see on a page, entry by entry, where they fail or do not decide. The re-sort's briefs carry the rules once this test has revised them.

The one-line opening of each entry (its bold title) is to become the index that the coordinator loads in place of FACTS whole. The coordinator's earlier draft rules for openings were made in theory, and the curator rejected deciding them so. His points, from the plan: the path could be one letter with a legend; he does not see how a mark for an open defect or an undecided choice applies; the search words that a lookup would use are fine. So the second question: which candidate rules for an opening hold on real openings?

## The entries

About 40, from three sources:

- the 30 entries of the experiment's sample of bodies (`explorations/coordinator/experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`): F-19, F-44, F-54, F-67, F-78, F-90, F-108, F-130, F-143, F-157, F-163, F-174, F-237, F-252, F-256, F-280, F-286, F-291, F-299, F-314, F-332, F-343, F-359, F-365, F-374, F-388, F-395, F-404, F-407, F-408. Seven of them the sorting map keeps whole, though the map's own claims files put their claims under different subjects: F-19, F-44, F-90, F-130, F-163, F-343, F-388;
- the cases of the sorting map's pilot, first round, which bring F-63, F-102, F-103, F-111, F-141, F-179, F-228, F-240, F-279, F-351 and F-383 (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md`, section 7);
- for each entry, the map's disposition (section 5 of `MAP.md`; `map.json` beside it, too large to read whole: read it with a script). The map dates from 2026-11-24; an entry changed since then may no longer match it, and a worker refreshes the map tonight apart from you.

Read each entry with `explorations/coordinator/tools/facts-extract.sh 'F-N'`, and its report section where a rule needs it. Read no whole FACTS.

## What you do

1. Apply the rules to each entry as they are written. Do not improve them while you apply them: where a rule gives a wrong result, or two readings, or no answer, write it down and take the reading closest to the curator's goal (the plan, "The goal").
2. For each entry, write what it becomes: the entry or entries after the split, each whole, in the record's form, with `R-N` citations; and where each claim that leaves went (another entry by number, a ledger row, the history).
3. For each failure or gap of a rule: the rule, the entry, what the rule gave and why that is wrong or open, and the smallest change of the rule's words that would fix it.
4. Openings: derive two to four candidate rules from the real openings of these entries, the curator's points above among them. Apply each candidate to every entry's opening. For each, judge two questions per entry, those of the experiment's file 9: from the opening alone, can a reader tell when the body changes what to do (safety), and when the body is needed for a task (lookup)? Count where each candidate fails. Give no recommendation that the counts do not carry.

## The report

`explorations/coordinator/resort-rule-test-2026-12-02/REPORT.md`, with an INDEX line: the rules' failures and gaps, rule by rule, with the change of words for each; the candidate rules for openings with their counts; each entry's result; your decisions; and the questions for the curator in the form that `fortress-repo`'s `references/records.md` gives. Put the page's source in `evidence/` beside it.

## The page

The curator reads it in the morning on a phone, mostly by listening with iOS Speak. Load the `artifact-design` skill. From the `coordinator` skill, read only `SKILL.md`, the section "Talking to the curator", its first bullets and its part "**Pages.**": the page follows them. The house style is the page https://claude.ai/artifact/FoTnH7KzXt5MtGk3tTcZ8W: read it with the Artifact tool's `read` action and take its CSS and its Select button's script. A page built in that style, with a `build.py`, a `check.js` that tests it at 400 px in both themes with Playwright, and helpers, is in `/tmp/claude-0/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/scratchpad/pilot-page/`.

- Title: "Re-sort rules tested".
- First, what the page shows, in three or four sentences, and how to read an item.
- Then the rules' failures and gaps, one item per rule.
- Then the openings: each candidate rule as an item, with its counts and two or three example openings.
- Then one item per entry, in the form of "Pages": its new text whole, with the added words marked; its current text, collapsed; what changed and why, and which rule failed or did not decide on it, inside the item's Select range.
- References at the bottom of each section, numbered by item, outside the Select range.
- Plain short sentences, lists rather than tables, every term defined where it is used. The coordinating session is "the coordinator", never "you". No question to the curator on the page: questions go in your final message.

Publish the page yourself with the Artifact tool, as a new page, with the icon word "document". If the publish is refused, or you have no Artifact tool, leave `page.html` in `evidence/` and say so.

Commit the report and `evidence/`, with the INDEX line, and push.

## Your final message

The page's URL; the report's path and the commit; the counts (entries tested, rule failures, rule gaps, candidate openings tried); the curator's questions, one line each.
