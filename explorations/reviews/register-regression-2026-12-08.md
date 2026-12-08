<!-- The skills' register regression traced, 2026-12-08: when the ASD-STE100 pass ran, which countable markers fire on the curator's examples of the slipped register, their rate per 1,000 new words week by week since, the worst commits with their writer and tier, whether the Fable week caused it (it did not), and a register check proposed for skills-lint.py. An Opus worker's report for the coordinator, saved as it came; its scripts are in evidence/ (commits.json, 1.9 MB, regenerable, left out). -->

# The skills' register regression, traced

Kinds: [git] read in git; [m] measured by my script; [inf] inferred. Scripts: /tmp/claude-0/s/942566632896/scratchpad/ste/ (markers.py first).

STE pass [git]
- 10-05: register set in POSITIONS (8b420b509b); fortress-repo rewritten "halfway toward STE", 075e55d447..073d3f6070.
- 10-08: principles file (7160a4aa65); writer brief "Write in ASD-STE100, at least halfway" (ea4d2f1bfb, 98c771ddf0); every fortress-repo part rewritten (24af7743b6).
- 10-13: coordinator written from scratch (7b434aae52), fixes f6bc1aa753.
- The brief's register rules are unchanged since 10-08.
- Pass baseline [m]: 21.5 markers per 1,000 words, 12.1 words per sentence.

Markers on the examples [m] (ex1: "No order to commit nothing..."; ex2: "Give workers the planning...")
- Fragment (no finite verb): ex1 only. About 50% precise on the corpus; rare; no trend.
- So/Thus/Hence opener: ex1.
- Semicolon: the pre-97 text (42b7d97c85) he also called Claudism.
- Sentence over 25 words: ex1 (29).
- Clause stack (2+ of as, unless, since, where, which, except...): ex1.
- Noun + "of" ("the reviews of plans", "no commit of its files"): ex1, ex2; also the first STE draft of 102, which the cold read then fixed.
- Inanimate possessive ("the record's pass"): pre-97 only; common even in the pass (13 per 1,000).
- Nominal suffixes: ex2 only, no trend. ", not" and mid-sentence colon: silent on all, no trend.
- Praised 97 (d50118eda1) and 102 at HEAD: zero hits.
- Not mechanical: coined labels ("committing part").

Trend by week [m] (first seven markers in new sentences added to both skills, without sources.md, revival-changes.md and the mechanical R-N rewrite; per 1,000 words, then words per sentence)
- 10-05 (the pass): 24.4, 13.1
- 10-12 (coordinator rewrite): 29.0, 13.9
- 10-19: 38.5, 16.3
- 10-26: 52.6, 17.8
- 11-02: 36.7, 18.5
- 11-09 (Fable from 11-10): 42.9, 17.5
- 11-16: 42.5, 17.8
- 11-23: 43.8, 17.6
- 11-30: 33.7, 17.9
- 12-07: 37.1, 17.6
- Sentences over 25 words: 2.2 per 1,000 at the pass, 7-13 after.
- Whole skills: coordinator 23.7 (10-14) to 29.1, 6.2K to 15.7K words; fortress-repo 25.0 to 32.6, 16.9K to 31.5K.

Worst commits [m; writer and tier from git]
- b1c54a47b3 10-22 (110 markers, 3.4K words) and 42a8627827 12-07 (99, 3.2K): orientation workflow's consolidations, installed by the skill writer; Opus.
- 475be9b389 10-19 (73; 48 per 1,000), 0707ac9ace 10-17 (65), 6c14730295 10-16 (57): coordinator's skill writer, landing updates and cold-read fixes; Opus.
- f00fd0c2b5 10-31 (69 per 1,000), d8026c1d85 10-30 (63), c70c7cc1fb 10-30 (58): coordinator's writer on Opus; tasks from the coordinator while it ran on Fable 5.1.
- 86acf04074 11-20 (63), 182b3885ee and efcb7f924f 11-17 (59): landing workflow's writer, Opus.
- Fable-week entries in the top 20 by rate: 3a9bf9f868 (58), f88205fc59 (57), landing writer on Fable.
- His two examples: 2a46ab298d 12-02, overnight headless writer on Opus. Its task (briefs/21, Opus planner) said "planning, plan reviews, implementation and verification" and "never tells a worker to commit nothing". The list it joined (delegating.md, "What a brief holds") has held fragments ("No request to ...") since f6bc1aa753. The commit scores 19 per 1,000, under its week.

Fable week (11-10 07:42 to 11-17 05:56 UTC, 9a0f69e01a to 4569e7c59c) [git]
- Not the cause [m]: 38.0 in the window, 37.7 the week before, 42.6 the week after. 10 commits, 4% of the words since the pass.
- The coordinator itself ran on Fable 5.1 on 10-28 to 11-07, and on Fable about 11-10 to 11-17 [git]. Skill commits 10-28 to 11-07: 39.9; Opus days after: 39.8.

What else [m unless marked]
- The rise begins before any Fable, on 10-12 to 10-26, after 98af7d5ff0 (10-10) made each landing a writer update, a cold read and a fix round.
- Landing updates are worst: landing workflow's writer 48.0 (18.9 words/sentence), coordinator's writer on landings 43.7, held rules and drafts 31.5.
- Their task says "change it by the fewest words that make it true, as the entry or the row states it" (skill-task.md; his rule of 10-31). New facts get grafted into old sentences [inf].
- Landing text shares 21% of its 5-grams with FACTS, the ledger, POSITIONS and the landing files; the pass shares 2-3%. They carry the record's phrasing [inf].
- revival-changes.md is the orientation workflow's prose (78% of 5-grams verbatim), 35-42 since 10-22.
- Cold-read fixes outside landings lengthen: 33.1 and 16.7 words/sentence against 29.7 and 15.3 for the text they replace.
- The cold reader flags "a sentence that breaks the part's register": a baseline that drifts [inf].
- Writer tasks run 19-42 markers per 1,000 (possessive left out) against 9-11 for the pass. Tasks that asked for STE (97, 101, 102) gave 0-18 and about 10 words/sentence.
- The coordinator's context: the boot reads POSITIONS whole (8b16560989, 11-16) and cited FACTS. POSITIONS 53, FACTS 62, BOOT 71, HELD 53 per 1,000 (about 23-30 words/sentence), against 29-33 for the skills. Likely a larger pull on how it talks than the skills [inf].

Detector
- skills-lint.py [git]: line-based regex sets per skill (handles, status, provenance, authority, stale, structure, sources) and an ALLOW list. Prints "path:line: set: text", exits 1 on any hit. The writer runs it before each commit; the cold reader flags its hits.
- Proposal: a "register" set with a 30-line sentence splitter (a code span is one word; strip links, bold and list marks; split at . ! ? before a capital). Hits: So opener, semicolon, over 25 words, clause stack, noun + "of", and fragment only as "No/Not + noun" with no verb from a short list.
- Lint added lines only (--since REV, default HEAD). Whole files give 786 hits at HEAD.
- Same output, "path:line: register: <marker>: text", exit 1, ALLOW kept.
- --stats: per file, markers per 1,000 words and words per sentence, against the pass (coordinator 20.7 and 11.6; fortress-repo 24.4 and 11.5).
- Possessive, nominals, ", not" and colons: stats only, not hits.
- Run it on writer task files too.
