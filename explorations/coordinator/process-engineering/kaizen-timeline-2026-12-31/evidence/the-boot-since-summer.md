<!-- What was tried since September 2026 against a boot that fills the coordinator's context, with the size after each measure, and which of it helped: two independent answers of 31 December. Reading less at the start lasted (the index no longer read, the short boot of 29 December), shortening the texts grew back within weeks. Also: the 71K that the coordinator named on 29 December as there before its first step were 120K, some 25K of it both skills put back by the app and loaded a second time. -->

# The size of the boot, and what helped against it

Asked on 31 December 2026 of two fresh sessions that did not know of each other, as a test of the way to the workbench in the coordinator's skill: one had the old text, one the new. Each answers as the coordinator would, to the curator.

## The first answer

**Reading less at the start is what has lasted. Making the texts shorter helped each time, but they grew back within weeks.** The sizes below are my context at the first finished reply after a restart, from the transcripts. The list starts in September, because the boot became a fixed step then.

**Helped, and still holds**
- **The index of our notes is no longer read at the boot, since 16 November.** By then it cost 134K tokens each time. A count in October found that only about a tenth of the notes I used had come to me through that reading. Now I search it.

**Helped, tried once**
- **Your short boot of 29 December.** I loaded the facts by their opening sentences only, and then the decisions by their titles. The boot ended at 231K, or 242K with the titles. The one before it, on 28 December, ended at 350K.

**Helped, but grew back**
- **Shortening the facts and decisions.** Two cuts around 1 October saved 26K and 35K. The big one of 13 October took the boot from 354K to 238K. Nine days later a full boot was at 352K again. The facts file had about 90K characters after that cut, and has 992K now. New facts are written long, and hardly anything leaves.
- **Clearing the held list,** on 24 November, 7 December and 25 December. The second time saved about 5K tokens. Less than three weeks later the list was twice as long as before that clearing.

**Helped, but had a price**
- **The light boot, 22 October to 16 November.** I read neither the facts nor the decisions. It mostly ended between 150K and 190K, and later came up to 240K, because the held list grew. You sent about twice as many messages before the next compaction. But corrections that a look in the record would have spared you came about 5 times in 100 of your messages, against once when I had read both files. After the night of 16 November the decisions were read whole again.

**Didn't make the boot smaller**
- **The opening sentences of the facts, as the boot has used them since 5 December.** They came on top of the decisions, and of the facts that these cite, which I still read whole. The boot went from 237K to 257K, and to about 350K by Christmas.
- **Clones, since 22 December.** They can only save what comes after the boot.

**Where it stands**
- My skill still prescribes the long boot. So the next one goes back to about 350K, unless you name the short one.
- The short boot may have the light boot's weakness. I said that I'd read each decision whole before I act on it. Since then I've printed only one whole myself, the one on fixing defects as we go.
- This morning I asked you which decisions you reserve for yourself, and you said that this is on record. I can't tell if the short boot caused that.
- Your idea of a memory in levels, where a small top layer leads down to the detail, isn't built.

**My advice:** say "short boot" next time too. I'll have it counted how often I miss a decision, and then you decide if it becomes the rule.

---

**Commands and files used, in order.** All were read-only. `W` = `workbench.py`, `M` = `map.py`, `K` = `marks.py`, all from `/home/user/fortress`. `S` = `/home/user/fortress-wbskill/.claude/skills`, `E` = `/home/user/fortress-wbskill/explorations/coordinator`, `C` = `/home/user/fortress/explorations/coordinator`.

1. `S/fortress-repo/SKILL.md`, whole
2. `S/coordinator/SKILL.md`, whole
3. `S/coordinator/references/analysis.md`, whole
4. `S/coordinator/references/workbench.md`; `ls` of the tree, `git log -3`
5. `E/process-engineering/workbench/STUDIES.md`, whole
6. `grep` for boot and context in `E/process-engineering/kaizen-timeline-2026-12-31/TIMELINE.md` and `E/INDEX.md`
7. `TIMELINE.md`, whole
8. `M --rounds`, and `M --find 'boot' 2026-08-01 now`
9. `E/process-engineering/week-review-2026-12-18/evidence/context-scouts-2026-12-18.md`, whole; `grep` in its `REPORT.md`
10. `M 34`, `59`, `77`, `79`, `95`, `97`: the phases on the boot and the context
11. `K --topics`; `W --help`
12. `K --topic 'cost of a boot'`: all its points, 20 September to 25 December
13. `W --parts 2026-12-18 now`
14. `W a676d9ad-9fd6..ab5a6139-5951 --who both --final`: this morning's talk, which no reader has marked yet
15. `W ID -A 1` for `5bdc6182-b999`, `7463568a-7ac4`, `9f0266fe-5438`, `cca6f58c-3f8d`, `ebf95d65-f6bd`, `562eaceb-39a0`, `8ae69fb3-d5ca`
16. `W FROM TO --who curator --state --short`, filtered for boots, over four spans; `C/tools/turn-spend.py --help` failed, so I read its header
17. `git log` of the coordinator's `SKILL.md`, `positions-facts.sh`, `HELD.md` and `INDEX.md`, filtered for the boot
18. `grep` for boot in `C/HELD.md` (line 30, the short boot; line 89, the smaller boot by a memory in levels), `PLAN.md`, `review-queue.md`, `BOOT.md`
19. `W 2026-12-29T13:20 2026-12-29T14:10`: the short boot (`a9765526-469f`, `5c378e72-43fd`, `4d046b3e-3719`)
20. `W cd7109a6-022d -A 2`; `W 2026-12-24 now --grep 'boot' --short`
21. `C/tools/positions-facts.sh`, header and `--grounds`; `C/tools/turn-spend.py --short`
22. `W --at ID` for 18 boots
23. `W ID` for `887a3ea4-fbe8`, `b6679f2e-77c4`, `8b1203e0-c714`, `0f3e30b1-15e1`
24. `grep` in `C/postmortem-2026-11-16-light-boot/ANALYSIS.md` (points 6 and 9, lines 90 and 172 to 177)
25. `git show` of `8b16560989`, `c3e01466ef`, `7a4a04440f`; `K --context 'INDEX boot'`
26. A loop of my own in the scratchpad, `W --parts` with `W --at`, for the size after every restart from 14 September to 29 December
27. `W 2026-12-29T13:22 now --grep ...`; `M --moves`
28. `M 19`, `24`, `48`
29. `wc -c` of the record's files today, and `git show COMMIT:FILE | wc -c` at six dates
30. `C/process-engineering/record-consolidations-2026-12-23/REPORT.md`, first 30 lines
31. The openings of `explorations/reviews/copy-practice-2026-12-24.md`, `explorations/reviews/clone-hook-2026-12-25.md` and `C/process-engineering/full-context-2026-12-25/REPORT.md`; point 23 of `C/process-engineering/workbench/REQUIREMENTS.md`
32. `W ID` for `3f5f3a3a-865d`, `b88eb4b5-6647`, `1fdde465-2a87`, `dde175db-f87b`, `3d2534df-2b30`
33. `W 2026-12-05T09:23 2026-12-05T13:20` and `W 2026-11-16T20:00 2026-11-17T06:35`, both with `--grep`
34. `W 2026-12-29T13:26 now --who curator --grep ...`; `K --became a9765526-469f`
35. `W --hand now --grep 'POSITIONS|positions-facts|facts-extract'`; `turn-spend.py --short` for the boots of 28 and 29 December (+230K and +111K)
36. A short Python filter over the session's raw transcript, for each look into the decisions since 29 December 13:22 UTC; `W 03e68d48-e1e4 -B 1 -A 2`

## The second answer

**Reading less at the start has helped and lasted. Shortening the texts helped each time too, but they grew back within days or weeks.** The sizes below are how full my context was after a boot.

**What helped and still holds**
- **No longer reading the index of notes.** In mid-November a full boot took me to 563K, and the index alone was over 130K of that. Since 16 November I only search it.
- **Reading the facts by their first sentences,** your idea, since 5 December. The boot stayed at about 250K, but I had every fact in view again. Before that, I read only the facts that your decisions rest on.
- **The shorter boot you ordered on 29 December.** Facts and decisions came by their openings and titles only, and I ended at 242K. The boots of the week before ended between about 320K and 370K.

**What helped and was lost again**
- **Cutting the facts and decisions.** The best cut was on 13 October: the boot fell from 354K to 238K the same day. Ten days later a full boot was back at about 340K. The cuts of 20 September and 2 October went the same way.
- **Why it grows back:** new facts arrive long, and few ever leave. On 25 December we changed the workers' instructions, so that a fact is kept only if later work would go wrong without it. No batch has run since 26 December, so nothing shows yet whether that works.

**What helped at a price**
- **The light boot from 22 October,** without facts and decisions, ended at about 155K. But you then had to correct me on things that a search would have settled in 19 of 398 messages. After full boots it was 2 of 202. So your decisions came back into the boot on 16 November.
- **A clear instead of a compaction** starts me about 35K lower, but I lose the summary of our talk.

**What didn't make the boot smaller**
- **The clones.** They keep searches out of my context after the boot. They don't touch the boot itself.
- **The trial cut of 24 November.** It made the text only 10 to 27 percent shorter, and you stopped it.
- **A small core page, or a memory in levels.** Both were proposed, and neither is built.

**Why it got so big again in December:** your decisions, and the facts they rest on, were read whole. Since early December the decisions grew by more than a third, and those facts about doubled. By my estimate the two are now about 110K of a normal boot. They are what the boot of 29 December left out.

**One number I gave you that day was wrong.** I said 71K was there before my first step. The transcript shows 120K. Part of that is both my skills, which the app puts back after a compaction and which I then load a second time. That's roughly 25K, and I found no attempt to mend it.

**What's still open:** you haven't said whether the boot of 29 December becomes the normal one. I'd keep it. Its risk is that I miss a decision because I only know its title. I found no check of that on file.

---

**Commands and files used, in order** (`W` = `.claude/skills/coordinator/scripts/workbench.py`, `pe/` = `explorations/coordinator/process-engineering/`; nothing in the tree was changed or committed)

1. Read `.claude/skills/fortress-repo/SKILL.md`
2. Read `.claude/skills/coordinator/SKILL.md`
3. `git status -sb`, `date -u`, and `cat .claude/skills/coordinator/references/analysis.md`
4. `cat .claude/skills/coordinator/references/workbench.md`
5. `cat pe/workbench/STUDIES.md`, and `ls` of `pe/` and `pe/workbench/`
6. `grep -i boot explorations/coordinator/INDEX.md`
7. `git log --grep=boot`, and `git log --grep=Remedy-test`
8. `cat explorations/coordinator/BOOT.md`, and `grep` for boot, context and compact in `explorations/coordinator/HELD.md`
9. `find` over the newest study folders in `pe/`, and `git log --oneline -20`
10. `cat pe/kaizen-timeline-2026-12-31/TIMELINE.md` and `pe/workbench/phases/PHASES.md`
11. `cat pe/workbench/accounts/told/11-23-the-record-grew-back.md`, `pe/next-steps-2026-12-31/seven-questions.md`, and `HELD.md` lines 28 to 34
12. `cat explorations/reviews/copy-practice-2026-12-24.md`
13. `python3 pe/workbench/phases/map.py --find boot`
14. `W --help`, and `W --parts 2026-08-18 now`
15. `grep -i boot` in `explorations/coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md` and in `pe/record-growth/README.md`
16. `map.py --find boot` again from 13 October on, and `map.py 34`, `48`, `59`, `79`, `95`
17. `sed` of `pe/record-consolidations-2026-12-23/REPORT.md` (lines 1 to 60, 125 to 185), and `cat pe/record-growth/boot-size.csv`
18. `W --parts 2026-09-15 now`
19. `W --at` and `W --rows` for 29 December
20. `W a9765526-469f -A 12 --final` (the boot of 29 December)
21. `W 2026-12-18T00:30 2026-12-18T01:35 --who both --final` (the talk about the boot's size)
22. `ls` of the lenses in `/home/user/fortress-transcripts-blinded/workbench/`, and the head of one `screens` file
23. `W 2026-12-18T00:57 2026-12-18T01:35 --who coordinator --final`, and `W --grep 'smaller (start|boot)…' 2026-12-24 now`
24. An inline Python count over `workbench/conversation/*.jsonl`: context at the start of each stretch, and at the first message or notice after five tool calls
25. `W --grep boot --who curator 2026-12-04 now --short`
26. An inline Python join of the lens `screens` with `conversation`: the first context screen after each boot
27. `explorations/coordinator/tools/positions-facts.sh --grounds` and `--openings`, all parts, counted with `wc -c`, and `wc -c` of the other files that a boot reads
28. `W 0acb26f8-ab41 -A 6`, `W c9041940-18ba -A 4`, and `W --raw 9ec14355-7f77`
29. `W 2026-12-25T15:35 2026-12-25T15:50`, and `W --at` for 25, 28 and 31 December (the boot after a clear)
30. A look for marks on the present stretch in the lenses `mistakes` and `way` (nothing there)
31. `sed` of `pe/full-context-2026-12-25/REPORT.md`, `git log -- .claude/hooks .claude/settings.json`, and `grep -i boot pe/workbench/REQUIREMENTS.md`
32. Inline Python on the raw transcript `fe616d40-….jsonl`: what stood in the context before the first step on 29 December
33. `W 2026-12-29T13:26 now --who curator --short` (opening words only), and `W 887a3ea4 --final` (the boot of 2 October)
34. `W 2026-10-13T22:54 2026-10-13T23:06 --final`, `W d5e8fb89 -C 1 --final`, and `W --grep INDEX 2026-11-16T12:00 2026-11-17T07:00`
35. Inline Python on the same transcript: which skills are put back after each compaction since 22 December, and their length
36. `git show -s a5a2c8e23f 2c91720c6b c3e01466ef`, and `W --file-at` for FACTS, POSITIONS and HELD on 5, 18 and 31 December
37. `grep` in the raw transcript for the token counts of the first call on 29 December, and `git log -- .claude/skills/coordinator/SKILL.md` for 16 to 18 November
