<!-- The checks behind the section "Is it sound?" of ../PHASES.md, 31 December 2026: the run over the whole talk with its cost; 20 turns of phases drawn at random, each held against the messages of its episode; the messages that two outside accounts name at the turns, and which of them the lens has; the cuts between the pieces; the phases that last a week and more; and how the way through the lenses to a track was measured. -->

# The run over the whole talk, checked

## The run

31 December 2026, 07:55 to 08:03 UTC. `phases`: 2,212 episodes in eight pieces of 300, one after the other, Opus at low, 147,635 tokens read and 46,845 written, 2.12 dollars. The rounds: one question, 0.25. `pleased`: 8,403 points in 34 questions side by side, Sonnet at medium, 2.69. No answer was refused by the script. Two of the 386 places of `pleased` lie in the part of the talk that still went on, and are not stored.

110 phases, 28 on what was built and 82 on how the two work, with 586 turns. 2,082 of the 2,212 episodes lie under a phase. How the 82 on the way of working ended: 51 without an end that the reader saw, 21 content, 5 overtaken, 4 let go, 1 still open.

## 20 turns, drawn at random

`random.seed(20)` over the 586 turns in the order of `map.py`. For each I read the curator's words in the episode in full and the coordinator's as the glosses give them, and for five of them the coordinator's messages too (6, 5, 14, 15, 18).

1. Phase 7, 08-23 13:00, `747f499c-b48b.1`: "The curator asked for fewer commits and terse messages, and fourteen were proposed." Holds.
2. Phase 16, 09-18 18:54, `c0f6021a-fc07.2`: "The script and its documentation were committed, with the launch left to the curator's go." Holds; a step on the way, no turn.
3. Phase 21, 09-23 06:02, `02cef57f-f705.19`: "The held-list process was recovered and written into the protocol." Holds.
4. Phase 22, 09-22 05:03, `49b6bfa3-4881.8`: "Forks were to be probed before batches, and errors and crashes driven to zero." Holds.
5. Phase 26, 09-27 06:22, `1bdb649e-5e70.1`: "The lost rules were found and restored on a branch." Holds.
6. Phase 31, 09-29 09:48, `936bcba6-24ab.6`: "The after-landing steps were written into the manual." Holds; a step on the way, no turn.
7. Phase 35, 10-02 18:26, `3a4d69a9-b9d7.1`: "The coordinator admitted widening the brief and proposed narrowing it." Holds.
8. Phase 41, 10-08 10:56, `fbe62e2a-5af4.1`: "The curator set the order: skills rewrite, then batch redesign, then batch 11." Holds.
9. Phase 42, 10-08 18:52, `32e00504-375f.1`: "The curator's questions led to an architecture section with a map of big ideas." Holds.
10. Phase 52, 10-19 21:15, `92cc2e40-28db.1`: "Opus and Fable reviews judged the Haiku work, and the record was corrected." Holds.
11. Phase 63, 11-07 05:08, `0bb568a3-b385.1`: "All well-defined, non-conflicting work was to go into the next batch, and ten rungs passed review." Holds.
12. Phase 63, 11-06 11:50, `1f2c1c5e-89ae.3`: "The curator wanted walk and compiler to behave alike on the Any natives." Holds.
13. Phase 65, 11-03 18:03, `bd86cd2c-5df4.1`: "The coordinator promised delegation, and the boot note and held list were trimmed." Holds.
14. Phase 65, 11-05 11:15, `94007e53-c02a.1`: "The review queue was sorted and cut down." Holds.
15. Phase 67, 11-05 07:49, `a42df62f-e802.1`: "The update script matched the writer's block, and the glossary was fixed." Holds; turns nothing.
16. Phase 79, 11-30 21:06, `bea83b07-20f1.1`: "The curator wanted entries split and merged, clear opening rules and a pilot, and the openings script was done." Holds.
17. Phase 80, 11-30 19:58, `4ce46749-5c18.10`: "It was settled that the orientation stays small and is read whole." Holds.
18. Phase 84, 12-08 08:29, `b02dc210-c248.1`: "The neglected review queue was triaged: 77 of 102 items leave and 33 wrong defaults go to batch 39." Holds.
19. Phase 89, 12-14 11:43, `601106c4-137d.1`: "Consolidation was confirmed as first in the plan, as B0." Holds.
20. Phase 92, 12-18 12:36, `efa81e41-234f.5`: "P-102 was reworded so that test first is pragmatic and fits non-defect work." Holds.

## The two outside accounts

The key is `../key-whole-talk.json`, copied from the two papers after the lens had read and before anybody compared. `phases.py --score OUT KEY` makes the count again, with the share that a message nobody picked would reach.

- **Rounds on the process, 55 messages:** 44 set off or turn a phase, 6 lie within one, 5 nowhere. Each of the sixteen rounds has at least one trigger among the 44.
- **The five that are nowhere:** `8c8692c2-9e0c` (21 August, the wall of text), `2a003c85-4278` (26 August), `4479ed08-4bc6` (16 November), `93ce32f3-6cb6` (30 November), `7bf1a4b8-971a` (13 December, the older model). Each lies in an episode whose one line tells of something else, for example "wanted the bounds-check fix removed". The reader sees that line alone.
- **Turns of the building, 32 messages:** 19, 12 and 1. The one that is nowhere is `eae34322-c871`, 23 August, a question with no answer yet.
- **By chance:** of his 2,760 messages of 200 characters and more, 34 in 100 set off or turn a phase on the way of working, and 13 in 100 one on the building. Of his 763 of 800 and more, 43 and 15.
- **The thirteen periods:** ten show as a phase or a chain of phases. The small repairs (9), the weeks to the compiled microGPT (10) and the structure of the compiler (13) lie inside a longer one. The turn into 10, on 7 December, and the one into 13, on 25 December, are named there. The one into 9, on 23 November, is not.

## The cuts

A piece ends after 300 episodes: 19 September, 2 October, 17 October, 6 November, 30 November, 15 December, 24 December. Eleven times a phase was open at a cut, and all eleven were taken up behind it under the same name. One round fell apart: "Skeptics that review without building, and one reused build" ends with the piece of 2 October, "Why tokens are wasted and how batches should run" begins with the next, and neither says that it goes on. The rounds above bring the two together again.

## Phases that last a week and more

Seven: 8 (22 days), 9, 30, 51, 63, 73 (24 days), 89. I read the turns of 8, 30, 51 and 73 with his words beside them. They hold. But the names of 30 and 51 fit their first days alone, and in 73 twelve turns stand for 24 days and nineteen landings.

## Which episode belongs to which track

Each phase names its episodes. By the thirteen wide topics of `events.py` and a majority of the points, 73 of 100 of them came out on the track of their phase. By where the readers of all other phases had put each narrow topic, and a third of the points, 82.
