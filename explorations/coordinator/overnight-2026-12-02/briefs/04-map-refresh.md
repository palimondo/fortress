<!-- The brief of the Opus worker that refreshes the sorting map of FACTS of 2026-11-24 for the entries changed and added since, and takes in the experiment's characterization of entry bodies under the re-sort's rules as the curator took them. -->

# The sorting map, refreshed

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort xhigh. You write a new map; you change no entry, row or older file.

## The problem

The sorting map of FACTS is the plan of the coming re-sort of `explorations/coordinator/FACTS.md`: each entry's claims by subject and by kind, the groups of entries that overlap, each entry's disposition (stay, rewrite in place, merge, split, not about the tree), and the chunks for the writers. It is `explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md` with `map.json`, built at `52a959b77` from twelve claims files beside it, by the briefs `brief-claims.md` and `brief-map.md` there, which are its method.

It is out of date in three ways.

- **Entries.** Since it was built, 80 entries changed, 19 of them in their opening, and nine are new: F-410, F-411, F-414 and F-416 to F-421 (`explorations/coordinator/record-consolidation-plan.md`, "What each step rests on", "FACTS"; count again at your base). F-175 is corrected tonight, apart from you.
- **The rules.** The curator took the re-sort's rules on 2026-12-01 (the same file, "Open questions for the recap", question 2). Among them: a claim takes its own conditions, meaning, tests, evidence and report section with it; a sentence that does two jobs goes with the claim that it serves; a defect's description goes to its ledger row, and a bare verdict with its row number stays as a pointer; only the mechanism that a worker needs stays; nothing "goes to the report", since the report is already the entry's source. The map's dispositions came before these rules, for instance where they move a claim of the kind detail or history out of an entry.
- **The bodies.** The curator asked (question 1) that the refresh take in the experiment's characterization of entry bodies: each sentence a claim, condition, mechanism, evidence, history or requirement (`explorations/coordinator/experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`). The map has its own kinds (property, defect, history, plan, choice, detail, tests, pointer), and the plan had used the experiment's only for the openings.

A comparison of the map with the experiment's 30 entries (the plan, "FACTS", "The map against the experiment's sample") found seven entries that the map keeps whole though its own claims files put their claims under different subjects: F-19, F-44, F-90, F-130, F-163, F-343 and F-388. The refresh settles each.

## Your base

Read FACTS at one commit, your base: `main`'s head when you start. Read it with `git show <base>:explorations/coordinator/FACTS.md` and `facts-extract.sh`, so that commits landing during your work do not move it. Tonight the row-citation rewrite changes only the form of row citations, from "row N" to `R-N`, and the night's row splits repoint some of them. A change of citation form alone does not make an entry changed. Write your map's citations in the `R-N` form. Name your base in the map.

## What you do

Decide how the map takes in the body characterization, and say how and why as a decision of your report: the experiment gave six parts, the map eight kinds, and the rules say which parts travel with a claim. Then:

1. List the claims of each changed and new entry, and of F-175 and the seven above, in the claims files' form (`brief-claims.md`), with the body characterization taken in.
2. Re-judge every disposition of the whole map that the taken rules change, for instance a claim of the kind detail or history that is a condition or a mechanism that a worker needs. If that is more than one pass can hold, do the entries of step 1 first, then the claims of the kinds detail and history, and list what remains.
3. Refresh the subjects, the owners, the groups of overlap and the chunks where steps 1 and 2 change them. Keep the map's terms.
4. Read `map.json` with scripts; it is 472K characters.

## Output

A folder `explorations/coordinator/sorting-map-2026-12-02/`:

- `MAP.md`, with a header comment whose first sentence says what it is, and an INDEX line. A writer of the re-sort reads this one map, not the old one beside it. Open it with a section "Since 2026-11-24": your base, the method of the refresh, the counts (entries refreshed; dispositions changed, by old and new disposition; claims re-judged, by kind), and the seven entries' verdicts. Then the old map's sections, refreshed. Its first two sections are for the curator: plain short sentences, each term defined where it is first used.
- `map.json`, refreshed whole, in the old file's form.
- `evidence/`: the claims files of step 1, the scripts, and the list of what remains.

Commit the folder with its INDEX line, and push.

## Your final message

The base; the counts of "Since 2026-11-24"; the seven entries' verdicts, one line each; what remains; the commit; and the questions for the curator, in the form of `fortress-repo`'s `references/records.md`.
