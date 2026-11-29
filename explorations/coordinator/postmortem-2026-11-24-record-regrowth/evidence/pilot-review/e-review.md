<!-- Brief E, combined: Part 3 (the totals of the verdicts on the pilot's 49 entries) and the four parts by reference; the page "Pilot entries reviewed" is built from these files. -->

# The pilot's entries, reviewed as the curator reviews them

The page: "Pilot entries reviewed", https://claude.ai/artifact/XXzz3rVGpLVZxCDS8BHBGq (published 2026-11-29). It shows the totals first, then the curator's questions on the seven entries that he read, then the other 42 entries in the order of the pilot's page.

## Part 3: the totals

Four reviewers judged the 49 entries of the pilot one by one, by the curator's questions: what the entry says, whether it is news, whether it is a defect carried as text, what a worker does differently with it, and a verdict.

| Verdict | Entries | Old characters | Characters kept |
|---|---:|---:|---:|
| Stays as a fact | 0 | 0 | 0 |
| Shrinks to one or two sentences | 7 | 12,393 | 3,383 |
| Leaves FACTS, because its home holds it | 40 | 44,854 | 0 |
| Leaves once the defect is fixed | 2 | 1,203 | 0 |
| All | 49 | 58,450 | 3,383 (5.8 %) |

| Group | Entries | Old characters | Kept |
|---|---:|---:|---:|
| The seven that the curator read | 7 | 8,722 | 361 (4.1 %) |
| Round 1, the other twelve | 12 | 11,750 | 0 (0.0 %) |
| Round 2, the chunk on inference | 30 | 37,978 | 3,022 (8.0 %) |

Characters count each entry's line in FACTS with its leading "- ", as the pilot's page did (`git show HEAD:explorations/coordinator/FACTS.md`; the 49 lines are the same at the pilot's base `92f2e628d4`). The round-2 files count without it, two fewer for each entry. The kept characters are the reviewers' own counts of their shortened texts: F-157 361, F-78 337, F-364 603, F-137 473, F-141 652, F-143 308, F-228 649. The two that leave once a defect is fixed are F-43 (the overloading checker's memo) and F-98 (the harness's misspelt key). Until the memo is deleted, F-43 keeps two sentences, 292 characters more.

Carried out, the verdicts keep 3,383 of 58,450 old characters, 5.8 %.

What the entries that leave have in common. Each of the 42 entries that leave restates something that another file of the tree already holds, and most name more than one such home. A ledger row is the home of 23 of them: the row holds the defect and its way around. A report is the home of 21: it holds the detail, the measurement and the history. The revised specification is the home of 12, most often its inference chapter, which the revival wrote from the same decisions; a decision of the curator is the home of 9; and the worker skill is the home of 12. What stays is the seven shortened texts: choices that a worker made and the curator has not decided, the order of the checker's attempts, and measured differences between walk and the compiled path.

The counts of homes are the coordinator's reading of the homes that each verdict names (table `HOMES` in the page's `build.py`, scratchpad folder `pilot-entries-reviewed/`); the code or a test is named as a home of 15.

A caution. The four reviewers were briefed to judge as critically as the curator did. The verdicts are their judgement from reading the source, not a measured result: no worker was tested on a record without these entries. Where an entry's only other home is the worker skill, the skill was written from the record, and its list of sources (`.claude/skills/fortress-repo/references/sources.md`) cites the entry. That entry is the source, not the copy. This is true of five entries: F-179 (the two copies of tasks and transactions), F-102 and F-103 (`XXX` tests), F-104 (how a compiled test catches a wall of the code generator) and F-383 (a static error that counts as a refusal at load); and of F-98 (the harness's keys), once its defect is fixed.

## Parts 1 and 2, by reference

- Part 1, the curator's questions on the seven entries that he read (F-351, F-279, F-157, F-63, F-286, F-297, F-64), with the five points for each: `e-part1.md`.
- Part 2, round 1, the other twelve entries: `e-part2-round1.md`.
- Part 2, round 2, the chunk on inference, first share (fifteen entries): `e-part2-round2a.md`.
- Part 2, round 2, the chunk on inference, second share (fifteen entries): `e-part2-round2b.md`.

The page uses the four files' text as it is, with three changes for the page's rules: the two round-2 introductions name their entries by share instead of a bare list of numbers, name FACTS instead of its file, and the second drops a commit from a sentence (the commit stays in the references of F-114 and F-143). On the page, the first use of an entry number in each item carries its subject in parentheses, and each item's references sit at the bottom of its section, outside every Select range.
