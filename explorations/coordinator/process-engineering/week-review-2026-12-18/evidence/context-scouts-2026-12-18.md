<!-- The two Sonnet scouts that the curator asked for at 00:56 UTC on 2026-12-18, their reports as they handed them back (01:00 UTC), saved at the week review's finding w6 A8, since the coordinator gave them to him in chat only: (1) how the context after each boot grew from about 250K to 290K tokens; (2) the last two stretches from a boot to a compaction compared, and where the coordinator did a worker's job or read more than it needed. His words that asked for them: HELD.md, "Held in chat (2026-12-18)", 00:40 and 00:56. -->

# The context scouts of 2026-12-18

## 1. The post-boot sizes (handed back 2026-12-18T01:00:28.184Z)

**Short answer.** Post-boot context grew from about 235-265K (12-06 to 12-08) to about 280-290K now. The boot's own reads account for the increase. Nothing else in the boot grew in a way that matters. FACTS contributes about +22K tokens, POSITIONS about +11K, and HELD about +15K. A smaller baseline and fewer skill-file reads offset about -13K. Large facts that the decisions cite are the biggest single driver. Decisions and cited facts are what grow the FACTS and POSITIONS reads. HELD.md is a third driver that is unrelated to them.

**Method.** Context size is `input + cache_read + cache_creation` tokens from each assistant message's usage in the transcript. "Post-boot" is the context just before the curator's first human message after each boot's `positions-facts.sh --boot` call. The transcript starts at 2026-12-06 23:36 UTC, so boots from 12-05 13:16 (when `--boot` landed) up to that point are not covered. Per-component token costs are the context increase across the turn that read each file. I rebuilt the boot's byte sizes at each boot's commit with `git show`. All times are UTC.

**Post-boot sizes** (the curator's own posted figure is marked; the others are derived from the transcript):

| Boot (UTC) | Post-boot ctx | Context at first assistant turn, before any boot read | Note |
|---|---|---|---|
| 12-06 23:39 | 256K | 126K | the 23:49 message says "260k" |
| 12-07 02:13 | 235K | 102K | |
| 12-07 17:38 | 253K | 102K | after /clear |
| 12-08 00:18 | 250K | 113K | |
| 12-08 06:48 | 264K | 118K | |
| 12-08 10:48 | 260K | 132K | |
| 12-08 14:48 | 270K | 103K | |
| 12-08 18:49 | 248K | 118K | |
| 12-08 23:02 | 292K | 128K | 37K of other work before his message |
| 12-09 17:21 | 264K | 123K | |
| 12-10 12:44 | 287K | 123K | |
| 12-10 21:06 | 269K | 127K | |
| 12-12 00:33 | 310K | 130K | 74K of other work |
| 12-12 12:21 | 291K | 126K | |
| 12-12 23:44 | 201K | 129K | interrupted mid-boot, not comparable |
| 12-13 03:25 | 278K | 125K | |
| 12-13 20:26 | 270K | 107K | |
| 12-14 10:33 | 291K | 124K | |
| 12-14 20:18 | 300K | 108K | |
| 12-14 21:49 | 358K | 132K | 83K of other work |
| 12-15 05:14 | 281K | 108K | |
| 12-15 15:33 | 279K | 108K | |
| 12-15 23:21 | 297K | 116K | |
| 12-17 07:36 | 318K | 120K | 73K of other work |
| 12-17 12:49 | 296K | 119K | |
| 12-17 23:57 | 317K | 121K | |
| **12-18 00:45** | **288K; he posted 290.2K at 00:46** | 118K | |

Excluding other work, the boot reads plus the baseline come to 208-257K in the early boots (12-06 to 12-08). They are 264-289K from 12-12 on, and 277K for the 12-18 boot.

Two things in this series are not the boot:
- The 290.2K he posted is the first and only post-boot size he posted in the transcript. His other posted sizes (527.9K, 400.1K, 303.8K, 744.1K, 450K) came mid-session.
- At 00:39 he said he had just rebooted me at 500K, and it showed 450K. That was the 12-17 23:57 boot, which took the session from 317K at 00:02 to about 450K by 00:37. The bloat came after the boot, not from it.

**Where the boot's tokens went** (measured, first boot against the latest boots):

| Component | 12-06 to 12-08 | 12-18 00:45 |
|---|---|---|
| FACTS read (`--boot`, 4 parts) | 45-48K | 67K |
| POSITIONS.md | 43-44K | 54K |
| HELD.md | 5-16K (partial reads) | 20K |
| Skills and their references | 19-26K | 14K |
| BOOT.md | about 5K or none | 3K |
| PROFILE.md | 4K | none |

On 12-06 23:39 the start was 126K and the end 256K. On 12-18 00:45 the start was 118K and the end 288K.

**Causes, with numbers (12-06 23:39 against 12-18 00:45):**

1. **FACTS boot output: 118.4K bytes to 178.0K bytes (+59.6K bytes), measured +22K tokens at about 2.65 bytes per token.**
   - **Cited facts printed whole: 76.2K to 120.3K bytes (+44.1K bytes, about +16.6K tokens).** `--boot` prints every fact that POSITIONS cites whole. The cited set went from 49 to 63 facts. It gained 16, 11 of them created since, and dropped 2 (F-18, F-396), net -5.0K bytes.
     - The 16 new cited facts total 36.7K bytes whole, about 2.3K bytes each. Their openings would have cost about 2K bytes. F-489, F-497, F-444, F-443 and F-502 are 2.5-4K bytes each.
     - The 47 facts cited both then and now grew from 71.2K to 83.6K bytes (+12.4K) as they were rewritten. F-341 went from 3.0K to 5.0K bytes, F-350 from 3.1K to 4.8K, F-290 from 1.4K to 3.1K, and F-75, F-294, F-333, F-11 and F-326 each grew about 0.8-2K bytes.
     - Citing a fact costs about 14 times its opening, so each new citation is expensive.
   - **Openings of uncited facts: 42.2K to 57.7K bytes (+15.4K bytes, about +5.8K tokens).** FACTS.md went from 331 to 423 entries (+92). The whole file went from 434.8K to 704.2K bytes, but only the openings of uncited entries are printed.

2. **POSITIONS.md: 120.6K to 152.3K bytes (+31.7K bytes), measured +11K tokens.** Decisions went from 107 to 126 entries. P-182 to P-200 are 19 new decisions, +27.6K bytes. The other +4.1K bytes is growth in existing entries (P-73 +1.4K, P-87, P-38, P-37, P-33). The 19 new decisions come from his answers: for example P-186 and P-187 (the run-time grain knob), P-188 and P-189 (the renames), P-190 to P-193 (the representation direction), P-195 to P-198 (rounding, integer types, aliases), P-199 and P-200 (class-file version and the frames model). Nine of the new decisions cite the new facts (P-182, P-186, P-191, P-192, P-193, P-194, P-198, P-199, P-200). The rest of the new citations went into older entries (P-8, P-29, P-33, P-38, P-48, P-84, P-151, P-176). So the decisions rest on new facts, and those facts are large.

3. **HELD.md: 19.3K bytes (12-07) and 39.2K (12-06) to 59.3K bytes.** The boot now reads it whole at about 20K tokens. Early boots read 5-16K tokens or read it partly. This growth has nothing to do with facts or decisions.

4. **Offsets.** The starting context is lower: 126K and 102K on 12-06 and 12-07, 118K on 12-18. Skill-file reads fell to 14K, from 19-26K. BOOT.md is smaller (6.8K bytes now, against 9.5K to 22.9K at various boots).

The boot's reads grew from about 93K tokens on 12-06 (FACTS, POSITIONS and HELD together) to about 141K now (+48K). The baseline and skills fell about 13K, which leaves a net of about +32K from 256K to 288K. Against 12-07/08, when he remembers about 250K, the gap is similar.

**Boot-only trend.** The boot-only figure rose from about 235K in the 12-07 to 12-08 boots to about 265-290K by 12-12 to 12-18. Most of the FACTS growth landed between 12-08 and 12-14. The 12-09 to 12-12 climb batches 39 and 40 added 25 entries and 10K tokens of cited facts. FACTS went from 482K to 670K bytes whole over 12-08 to 12-14. The 12-14 boot output was 165K bytes, and it rose to 178K by 12-18 as P-195 to P-200 landed.

Transcript: `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl`. My scratch scripts are in `/tmp/claude-0/s/942566632896/scratchpad/`. The repo was not changed.

## 2. The last two stretches compared (handed back 2026-12-18T01:00:46.345Z)

### Summary
The boot cost the same in both stretches (about 300-320K). The last stretch was not fatter per question. It packed 16 curator messages into 48 minutes, where the previous one spread 28 over 11 hours, and it spent about 33K tokens on extra reading and reasoning before its first reply.

Method: I reconstructed the main chain from the jsonl (compact_boundary records, assistant usage per distinct message id). Each context increase is split over the new blocks by character share. "Hidden reasoning" is output_tokens minus visible text and tool calls divided by 3.3. The deltas confirm that reasoning stays in context. All numbers are estimates and are good to roughly ±10%.

### The two stretches
| | Previous (S1) | Last (S2) |
|---|---|---|
| Start / end | 2026-12-17 12:49:25 → 23:57:19 UTC (11h08) | 12-17 23:57:19 → 12-18 00:45:00 (47 min) |
| Context | 98K at first call, 297K at boot end, 503K at the end | 100K at first call, 317K at boot end, 468K at the end |
| Curator messages | 30 (2 of them are the boot request) | 16 (3 of the 16 are interrupts or "Next"-style short ones) |
| Worker hand-backs | 4 | 3 |
| Coordinator turns (API calls) | 167 (141 after boot) | 113 (81 after boot) |
| Replies with no tool call | 31 | 14 |
| Growth after boot | +206K, about 7.4K per curator message and 1.46K per call | +143K, about 8.9K per curator message and 1.77K per call |

S1's long gaps (14:12→15:14, 15:14→17:29, 19:19→23:04) account for the hours. Per question and per call, the two stretches are close. S2 was about 20% heavier per message, and it started its post-boot phase about 20K higher.

### Where the context went (tokens, thousands)
| Kind | S1 boot | S1 after | S1 total | S2 boot | S2 after | S2 total |
|---|---|---|---|---|---|---|
| Baseline at first call (summary, system, tools) | 98 | 0 | 98 | 100 | 0 | 100 |
| Skill texts and attachments | 22 | 11 | 33 | 23 | 7 | 30 |
| Boot reads of the record (FACTS 7 slices, POSITIONS, HELD, BOOT, PLAN, skill references) | 159 | 8 | 167 | 164 | 5 | 168 |
| Own reads and searches (bash grep, sed, git, tails) | 10 | 37 | 47 | 13 | 19 | 33 |
| Output of own edit, commit and push commands (python heredocs) | 0 | 8 | 8 | 0 | 17 | 17 |
| Own tool-call text (commands, edits) | 1 | 27 | 28 | 3 | 20 | 23 |
| Hidden reasoning | 7 | 89 | 96 | 15 | 53 | 68 |
| Own replies and narration | 1 | 16 | 18 | 1 | 5 | 6 |
| Briefs to workers | 0 | 3 | 3 | 0 | 2 | 2 |
| Workers' returned results | 0 | 8 | 8 | 0 | 17 | 17 |
| Curator's messages and launch acks | 0 | 4 | 4 | 0 | 2 | 2 |
| Total | 298 | 212 | 510 | 319 | 147 | 466 |

- **Boot:** it costs about 200K above the baseline in both stretches. FACTS is about 101K, POSITIONS about 53K, and HELD, BOOT, PLAN and the skill references the rest. The boot itself ran in 2 minutes in both.
- **After the boot:** the largest item is hidden reasoning (S1 42%, S2 36%). Next come own searches and tool calls, then worker results. In S2 the biggest single worker result is the scout's 14.9K.
- **S1 after boot** is dominated by the coordinator's own reads and searches (37K) and its own reasoning. S2 adds 17K of command output from its own scans and edits, and 17K of worker results.
- **Briefs** are small in both stretches: 2-3K total.

### Where S2 did work a worker should have done, or read more than needed
Costs are the context growth over the span, reasoning included. The standard is "The standing goal": "Have workers also read the transcripts, the ledger rows, the source code and the long reports." Sonnet is named for archaeology and for fetching exact words.

1. **Hand archaeology on the session transcript, 00:13:55-00:14:20, lines 91738-91772.** The curator asked "Why can't we answer this now? I believe I already answered it before." The coordinator ran four python scans of its own jsonl, with outputs of 23K, 3K, 4.7K and 8K characters. The cost is about 16.5K tokens, of which 13.8K is tool output. Only after the curator's interrupt at 00:17:56 did it launch the scout. Delegating this at 00:13 would have saved about 14K of its own context.
2. **The scout round itself, 00:18-00:21, about 20K.** The brief ran 3,030 characters, and its process lines are the "narration" the curator called out at 00:19:42. It told Sonnet how to parse the jsonl: "Use python3 to parse the file... filter by timestamp and keywords. Don't print it whole." It also described the line structure. The brief output was 1.9K tokens. The brief also asked for every curator message in full plus the coordinator's messages before and after each one, with a 7,000-word ceiling. The result came back at 42.9K characters, or 14.9K tokens. A narrower ask, for example only the curator's answers and the two or three places the question was put, would have returned perhaps 3-4K. The over-large return cost about 10K. The process narration cost about 1K, and the wasted scan in item 1 about 14K.
3. **Boot extras before the first reply, lines 91345-91437, about 33K.** Of that, 12.6K is hidden reasoning (three turns with 3.8K, 3.6K and 4.2K), 9.6K is reads and 7.9K is bash searches. The reads were delegating.md (17K characters), PROFILE.md (9K), the BOOT-note-adjacent review-queue item 670 and 671 text, the REPORT.md of the probe, CLIMB-BATCH-42 greps and `check-index.sh`. The SKILL boot says "Read nothing that the boot does not name." Item 670 and the probe report belonged to a question the curator had not yet asked in this stretch, since its first message arrived two minutes later. About 15-20K of this was avoidable pre-reading. The question it was preparing for could have gone to a worker.
4. **The source-code check for alias expansion, 00:02:42-00:03:20, lines 91445-91494, about 9.5K.** The coordinator read PhaseOrder.java phase lists with grep and sed, then ran facts-extract. The standard says workers read the source code. A one-line Sonnet scout question would have answered "do walk and compiled share the expansion step?".
5. **Counting the runs of earlier batches, 00:33-00:34 and 00:28, lines 92022-92107, about 15K.** The curator asked whether the batch splits into runs. The coordinator ran four greps and loops over CLIMB-BATCH-30..42, one transcript scan, and reads of the fable-review text. The reasoning in this stretch was 4.4K. This is plain archaeology over the ledger and plan files, so a worker should have done it.
6. **More transcript digging in reply to the "bloat" question, 00:37-00:40, lines 92133-92171, about 6K.** It searched all session jsonl files for the string "OPtIoN 6" with `ls`, glob loops and `grep -rl` over the whole transcript directory, and left a background task running. The curator's reply ("Don't speculate. Just count your reads") shows he wanted a measurement, which it then produced.
7. **The record edits through python heredocs, spread over the stretch, about 17K of command output.** The edits were to review-queue.md, HELD.md, PLAN.md and POSITIONS (the P-199 entry, 00:08-00:10). The record's pass is the coordinator's own step ("record.md"). I count this as less avoidable, apart from items 8 and 9.
8. **Review-queue and PLAN reads for the P-199 and 670/671 edits, 00:08:26-00:08:51, lines 91592-91636, about 22K.** That includes 8.4K of bash reads and 8.7K of reasoning in three turns. Several of the reads were sed ranges of 30-60 lines of the queue and PLAN. Only the final part (queue counts) was needed for the edit.
9. **Boot note rewritten twice, 00:43, lines 92188-92205, about 8.5K.** The 6,980-character Write ran twice, with 3.2K and 3.0K output tokens, plus the commit. The second write was apparently a redo after a read of three lines. About 4K was wasted.
10. **Reasoning spikes.** Turns with 3.5-4.9K hidden reasoning for a tool call of a few hundred characters: 91361, 91419, 91552, 91650, 91827. Together they cost about 21K, of which about 15K was avoidable.

### What the comparison says
- The two stretches differ less in cost per turn than in pace. S2's curator spread across 16 messages in 47 minutes, with two interrupts. S1's 28 post-boot messages were spread over 11 hours.
- S2 grew faster per message and per call mainly through its own archaeology and the large scout return (items 1, 2, 5). Items 3 and 4 and 8 add about 65K of avoidable load against a post-boot total of 147K.
- Both stretches share the same 160K record boot. Cutting S2's boot reads to the named steps alone would have saved about 20K.

I changed nothing in the repo.
