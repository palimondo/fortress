<!-- Fable's review of the workbench's requirements and design, 2026-12-24: findings sorted by when each must change, with place, evidence, harm and the smallest repair; the five judgements asked for (requirements, design by number with three walked questions, what cannot change later, the least first version, the route to a memory); and what is right and should be kept. Read: REQUIREMENTS.md, DESIGN.md, README.md, STUDIES.md, the two waiting studies, the prototype's text and rows of context c252, and the repository's studies where a claim needed it. -->

# The workbench: review

**What was read.** The four documents, the two waiting studies, the prototype's conversation folder (504 files, 252 contexts, 4,739 curator rows), context c252's text and rows whole, `project-memory-2026-12-24/QUESTIONS.md` and the head of `HISTORY.md`, the light-boot analysis, the inventory's and spirals' pointer forms, the backup branch's tree. Nothing was built or run beyond counts.

**One limit.** The sample text ends at 09:12:36 ("has not ended"). REQUIREMENTS section 2 rests on words of 09:21 to 09:3x (marks as a layer, files first, memory, "what was read belongs to the record", "no mistake now that closes a route"). Those I could not check against the words; the earlier ones (08:52, 08:53, 09:03, 09:06, 09:08, 09:12) match the text exactly.

---

## Part I. Findings, sorted

### A. Must change before anything is built

**A1. The id is 8 digits in the prototype, 16 in the design.**
- *Place:* DESIGN §7.1; every `§` line of the sample and every `id` of its rows (`d7919751`, 29 of 29 rows eight characters; the design itself says the trial base used twelve).
- *Evidence:* DESIGN §7.1: over 1.67M records "eight digits are shared 617 times and sixteen never".
- *Harm:* the failure study's scripts are being fitted to this text now (study-failures, "What waits for the base"). A mark made on an eight-digit id points two ways in 617 places, and every id changes when the design's length arrives.
- *Fix:* fix the length at sixteen now, regenerate, and let the mark checker refuse any `ref` that is not sixteen hex digits (with optional `.n`) or one of the named prefixes. Nothing else of the form needs to wait for this.

**A2. A context is named by an ordinal, which the design itself says must not exist.**
- *Place:* file names `…c252.fe616d40`, rows `"context": 252`, head "context 252 of the conversation"; DESIGN §3 "What nobody needs: a number for each context: a month missing from the backup came back on 23 December, and would have moved every number after it"; §7.2.
- *Evidence:* the failure study's key names a context by "the time of the context's first message" (study-failures, "The key"); the same found month, or one found message, moves that too.
- *Harm:* every ordinal and every first-message time that a study writes down breaks silently when the base is rebuilt with one more record (W-1, W-14).
- *Fix:* a context's name is the id of the record that opened it (the compaction, clear or first record: `27561e72` for c252). File names may carry the time and session for people, but no study, key or mark names a file. The head says "context 27561e72", not "context 252".

**A3. The message rows store derived state, against W-8 and the design's own layer 2.**
- *Place:* the rows' fields `ctx`, `nboot`, `loaded`, `calls_before`, `out_before`, `cw_before`; W-8 "Nothing derived is stored"; DESIGN §2 "It holds what was measured, and nothing derived".
- *Evidence:* `ctx` is a sum over the answers' rows; `loaded` is a reading of the calls; the design says the state is "computed from the answers' rows" and a pass takes a second.
- *Harm:* two truths. When the state script improves (its match to the 74 panels is a median of 0, not an identity), stored and computed disagree and a study cannot say which it counted. These are also the very fields W-13 must hide, and they lie in the file a fresh worker greps.
- *Fix:* either drop them from the rows and have `--state ID` compute them, or rewrite W-8's second sentence to "derived numbers stand only in files that a pass overwrites whole, and are marked derived". Pick one and write it down; I would compute.

**A4. The stored text is not blind, and the studies plan to read from it.**
- *Place:* the `.txt` head ("models: opus-5-6 at xhigh", "121K tokens at the start, 364K after the boot"), every `§ work` line ("context +119K"); study-failures: "`study.py slim` then takes the text from the base" and "no model, effort or size of context inside the text"; W-13; DESIGN §6 "A blind share".
- *Evidence:* the design's blind share exists only as a sentence ("Not shown yet: … a blind share", REQUIREMENTS §6).
- *Harm:* the first real run of the failure study leaks what it promised to hide, and the trial's comparison of readers by effort is confounded by the readers knowing the model and the size.
- *Fix:* the share is one script command (as §6 says), and `study.py slim` calls it and nothing else. It keeps relative times (seconds since the context opened, so W-7's "how long" survives) and drops absolute dates, model, effort and sizes. A check greps the share for model names and ISO dates and reports hits; W-13 then promises blindness in the script's lines and a warning for the words, not blindness in the words.

**A5. The step inside the backup and the marks on its branch have no design.**
- *Place:* W-16 ("a fault in it neither stops nor slows the transcripts' backup"), README ("Base … Marks … on the backup branch `transcripts-blinded`"), DESIGN §7.6 ("The raw backup stays whole. Everything rests on it").
- *Evidence:* the backup script "pushes whatever branch its folder is on" (coordinator, 06:54); the backup branch's tree today holds `projects/`, `scripts/`, `README.md` and nothing else; a study's workers would write marks into the same folder between two backups; REQUIREMENTS §6: "Not shown yet: the step inside the running backup".
- *Harm:* a second writer on the one thing that must never break. A half-written marks file gets swept into a backup commit; a workbench pass that throws stops or delays the push; a worker's commit races the backup's.
- *Fix:* the workbench step runs after the backup's push, as its own process with its own commit, and the backup ignores its exit code. A study writes a round's marks into a temporary file and renames it into place once, and only the workbench step commits `workbench/`. Decide this before the first file lands on the branch, since moving it later means a second history.

**A6. The inputs of W-33 are a first-day need, and the harness's indirection is not named.**
- *Place:* DESIGN §5 and §7.5 ("the failure study needs them at its start"); "None of this was tried yet".
- *Evidence:* in the sample, the boot reads the record in slices of 27K to 28K each as `[28K result]`; this session's own large results are persisted to `tool-results/*.txt` and read back in parts (the harness says so in its output). The design stores "whether the result was cut" but nothing joins a later `sed -n` on that file to the call that produced it.
- *Harm:* "in the context, whole or cut" answers wrong for exactly the big reads, which are the reads of the record. Case 19 and the 25 light-boot cases rest on that answer.
- *Fix:* on each call's row keep the result's size, whether it was cut, and the path of the persisted file when there is one; a Read or shell command naming a `tool-results` path is joined to its producing call by that path. The stored command text (already planned) covers the rest. Do not block the first version on the parser of "numbers that came back": the raw step gives those later from the stored text. Block only on size, cut and path.

### B. Should change in the first version

**B1. W-2 covers only the curator's words.** Case 7 failed twice because readers got the coordinator's paraphrase; Understudy needs the coordinator's exact text before each curator message. The design stores both sides (table C), but no requirement holds it, so a later editor may drop the coordinator's replies to save space. *Fix:* W-2 "The words of both sides stand whole and unchanged".

**B2. W-3 has no rule for which sessions are coordinating.** The base is built from 406 sessions in 70 project folders (backup tree), workers and headless runs among them; a headless session's "user" turns are prompts, and the spirals study took three test prompts for messages. The design says only "the launching call is known for all but headless sessions". *Fix:* a short data file in the base lists the coordinating session ids (there are a handful: `bdff267d`, `fe616d40`, …). Only their typed, queued and page records are "curator"; everything else is "prompt" and never enters a conversation file.

**B3. W-4 has no visible carrier.** The heads of the 252 contexts say how each began and ended, and nothing about what could not be read. The fault of 15 December (a changed field order skipped 466 of 499 messages) would pass in silence again. *Fix:* each head carries "records: N read, M unparsed, K skipped (kinds)", and the pass prints a per-session count against a raw line count. The design's §4 numbers as a test are right but run only when someone runs them.

**B4. The mark form lacks four small things.** (i) W-11 says "and when": the form has `by` and `brief` but no time of marking; add `made`, or put one at the head of each round's file. (ii) `to` carries no relation; `kind` must then be the relation, so a mark has one relation; say so, and two relations are two marks. (iii) `words` is ambiguous where the same words occur twice in a message ("Yes."); add an optional occurrence number. (iv) `A..B` for a stretch needs an order, and uuids have none; define a stretch as lying within one context, ordered by the base, and an episode as a list of stretches. This matters for the memory (Part II.5).

**B5. W-15's test passes only if the skills point at the script.** `.claude/skills/coordinator/scripts/` does not exist on `main`; the texts that send a worker to transcripts (`coordinator/references/analysis.md`, `sources.md`, the cloud-container skill's "reading another session's transcript") are not named in the design. *Fix:* list them in DESIGN §9 "Leave behind" and change them with the first landing.

**B6. The run-to-batch ties belong in the first version, not under "can wait".** DESIGN §8 parks "75 runs with their batches" with the old marks; the failure study's key and cases name batches ("climb batch 44's run 2"), and W-20 says the tie is "still kept by hand". *Fix:* a script converts the existing table into the first marks file of kind `name`. It costs an hour and is the first real test of the mark form.

**B7. DESIGN §3 says "nobody needs … a stored readable text"; the curator decided the opposite.** 09:03 "store it somewhere in the project as a clean input material", 09:08 "Clean conversation is public, same as our transcripts"; W-15's fresh worker works "by plain search, reading"; the prototype stores the text. *Fix:* strike the words or qualify them ("beyond the conversation files"), so that a later editor does not drop the text to save 21 MB.

**B8. An unfinished context must not be shared.** c252's head says "has not ended", and its file changes at each turn (W-14 holds for finished contexts only). The failure study reads "whole contexts". *Fix:* the share command refuses, or marks, a context whose head says it has not ended.

**B9. The requirements after 09:12 lack their words.** Section 2 gives words for the earlier decisions and only times for the later ones (09:21 to 09:3x). The curator asked for provenance; put the words in, as for the others, so that a check like this one can reach them.

**B10. Page comments: times and ids.** The sample shows comments at minute precision ("00:35Z") and ids positional within a record (`a825c788.1`). Positional is stable as long as the record is, so it holds W-1; but if the harness's payload carries a comment id, prefer it, and store seconds where the record has them. Write the rule down either way.

### C. Can wait

- **C1. A row for every worker (5,620).** The two waiting studies need none of them. Keep in the base only what W-10 needs (launching call, session file, title); make sums and calls on demand per run (204 s whole, measured).
- **C2. `--file-at`, `--brief`, `--report`, the commit-to-agent join** (W-19, W-20): the design rightly puts them under "soon".
- **C3. The nearness script** (DESIGN §5 table): after A6's inputs exist and the failure study has shown which of the five answers it asks most.
- **C4. The second session** (W-31) and the sparse clone (W-23): measured, and nothing in the first version closes them, provided A2 and A5 are settled.
- **C5. Converting the old marks** (798 ties, 45 topics, 107 findings): by script, with `words` as the tie, when a study needs them.
- **C6. W-32**: nothing to do.

### D. Questions only the curator can answer

**D1. Is a memory part of the purpose, or a use that must stay possible?** (REQUIREMENTS §7, question 1.)
- *Substrate only (assumed):* the first version is smaller and lands sooner; episodes are made only when a study asks; the boot stays at 230K for now.
- *Memory as purpose:* W-26 and W-28 move to "soon"; the failure study's readers mark topics as a by-product (they already mark questions), one extra line per context; the boot can be rebuilt from episodes in January. It costs some blindness of the readers (they learn a topic vocabulary) and a few percent of the reading.

**D2. When are episodes and topics built?** (Question 2.) Tied to D1. Right after the reading: one pass, cheaper, but before anyone knows whether marks on the conversation pay. After the two studies: a second reading (about 5M tokens) but with a tested form.

**D3. How much time may a blind reader see?** Strict (none): cleanest, but W-7's "how long" is lost and a two-hour wait looks like two seconds. Relative only (my proposal in A4): durations and order, no dates. Full: as today, and W-13 is given up for the readers.

**D4. Where do marks live?** On the backup branch (design): base and marks come in one sparse fetch, the repository does not grow, but a study's `REPORT.md` and its counting script stand apart from its marks, and INDEX and `grep` in the main tree cannot see them. In the study's folder in the repository: report, script and marks together and searchable, but short quotes of the conversation enter `main` (the 09:03 decision concerned the conversation, not marks) and the repository grows by the marks. Either way they are public.

**D5. The rows for the workers (C1):** keep every worker's sums in the base from day one, at 46 MB and a longer pass, or only the coordinating sessions' rows and workers on demand. The studies of batches (cases 3, 4, 13, 18) want the first; the two waiting studies the second.

---

## Part II. The five judgements

### 1. The requirements

**What they say well.** The first group (W-1 to W-17, W-33) follows the curator's words of the morning and the two studies' needs closely; every requirement names its cases, and most have a test. The split into first day, soon and to-stay-possible is the right one.

**Missing.** (a) The coordinator's words (B1). (b) The rule that tells a coordinating session from a worker or a headless run (B2). (c) A carrier for W-4's "named" gaps (B3). (d) The time at which a mark was made (B4). (e) An acceptance test for the workbench against the ad hoc route, which the curator asked for at 06:50 ("how would we evaluate that?"): take the questions of this morning (13 to 16) and answer each in one call. W-9 and W-15 come near it; one line would make it explicit.

**Nobody needs.** W-32 ("Another store … made at any time") follows from W-8, W-14 and files; it states nothing a design could fail. W-29 ("A start that goes from one page down to the messages") is the memory's requirement, not the workbench's; keep it in the memory's problem page, not here.

**Two that contradict each other.** W-13 against W-2 and W-7: a blind share leaves out "the date", while W-2 keeps the words "with the time of sending, the time of reading" and W-7 shows "how long" a stretch took. The curator's own words carry dates ("on 20 December you wrote", "since 15 December"), so blindness to the date cannot be had in the words at all. A4 and D3 resolve it: relative times stay, dates go, and the promise is made of the script's lines only. (A second tension, W-8 against the prototype's stored `ctx` and `loaded`, is A3.)

**A solution in disguise.** W-33's second half: "So the base says of each call what it touched and how: read, with the range; a skill or a part loaded; searched, with the words; written; committed … with the numbers of the entries, rows and items that came back." The need is the first sentence (for a piece and a moment, a script says how near it was). The rest prescribes a parser of shell commands and of every tool's output; the design (§5) itself finds a better route, storing the command and reading it when asked. Keep W-33's first sentence and the test; move the "so" into the design. W-6 ("the unit is a context") is also a solution, but the curator decided it in words (09:06), so it stays as a constraint; its need, "a reader never sees a mix of two contexts and sees all of one", belongs beside it.

### 2. The design against the first day's requirements

| W | Met? | Note |
|---|---|---|
| W-1 | partly | right source (the record's uuid), wrong length in the prototype (A1); contexts by ordinal (A2) |
| W-2 | yes | typed, queued, page, with sent and read times; coordinator's words stored but unrequired (B1) |
| W-3 | partly | `>` quotes by script, other pasted text a mark: right. No rule for which sessions are the curator's (B2) |
| W-4 | partly | the numbers of §4 as a test: right; nothing in the files names a gap (B3) |
| W-5 | yes | `--raw ID`, same id live and in the backup |
| W-6 | yes | one file per context; head says how it began and ended; the live one is unfinished (B8) |
| W-7 | yes | one block per stretch with counts, tools, seconds, growth, the descriptions in order, sizes; the two forms were measured (69K vs 81K) |
| W-8 | partly | tokens on the answer row with the stop reason: right and important; derived fields stored on message rows (A3) |
| W-9 | yes | computed, median 0 against 74 panels |
| W-10 | yes | all but headless sessions |
| W-11 | partly | originals, append-only, `over`, `by`, `brief`: right; no `made` (B4) |
| W-12 | mostly | refs for part, stretch, call, worker, run, commit, mark, file@commit, entry: yes; one relation per mark unsaid, `A..B` unordered across contexts (B4) |
| W-13 | no, yet | designed as a sentence, not shown; the text that exists is not blind and the studies read it (A4) |
| W-14 | yes | 25-step growth test; except the ordinal (A2) and the live context (B8) |
| W-15 | partly | the script in the skill: right; the pointers from the skills unnamed; folder absent on `main` (B5) |
| W-16 | no | not designed (A5) |
| W-17 | yes | by construction, as long as the base is built from what the backup holds and from no other folder |
| W-33 | partly | the three stored things are the right three; the persisted-output indirection is missing (A6); nothing tried |

**Where it would fail in use.**
- The first failure-study run reads the non-blind text (A4) and its key breaks at the first rebuild (A2).
- A worker committing marks during a backup (A5).
- "In the context, whole or cut" wrong for the record's slices (A6).
- A reader's `words` pointing to the second "Yes." in a message (B4 iii).

**Three questions of next month, walked through.**

*Q-a (what the coordinator had in hand).* "On 23 December at 19:07, when `=` between numbers was put to the curator as open, did the coordinator have P-165 in its context, and had it seen the morning's landing?" Walk: the time finds the message's id; `--state` lists the context's rows since it opened: Reads and shell commands whose stored text names POSITIONS or `P-165`, the `loaded` skills, the compaction summary's id. P-165's text at that moment from git (`--file-at`, C2). Whether the morning's commit was ever in a tool result: a command naming `git log` in the stored text. *Works* once §5's three stored things exist. *Fails* where the query printed 200 entries into a persisted file and the coordinator read lines 1 to 60 of it: without A6 the base says "P-165 was in the context" when it was in a file on disk. Also fails for "read and not used", which the design admits and which is a mark.

*Q-b (unanswered questions).* "Which questions of the curator in December went unanswered for more than one turn?" Walk: the reading's `answers` marks (a shared kind) tie each coordinator message to the text it answers; curator messages with a question and no `answers` mark within N turns, N from the base's order. *Works* with the mark form as is. *Needs* B4 (ii): "answers" and "defers" are two relations, so two marks; and the `.2` split: a joined message with two questions is two ids, which is right.

*Q-c (the cost of a slip).* "What did the naming slip of batch 44 cost: which runs, how many agents, and when was the rule agreed?" Walk: `name` marks give run ids for batch 44 (B6); the workers' rows per run on demand give agents and tokens; the curator's words of 20 and 21 December by search in the text; the skill's text at those commits from git. *Works* only if B6 is in the first version; today the tie is a hand-kept table outside the base.

### 3. What cannot be changed later

**Named by the design (§7), and right:** the id's source and length; no file, line or ordinal in a mark; the split rule and the comment numbering; the mark's `at`, `to`, `over`; the stored command, sizes and harness rows; the raw backup whole.

**Right, with one correction each:** the id length must become real before the first mark (A1); the split rule for comments should prefer a harness id if there is one (B10).

**Not named, and as hard to change:**
- The identity of a context (A2): the opening record's id, not an ordinal or a time.
- The order that `A..B` rests on (B4 iv): within one context only.
- The identity of a worker in `worker:` refs: the agent id for launched workers, the session id for headless ones; say which, since a worker appears under both.
- The time a study keys on: `sent` or `ts` (read). The failure study's key uses "their times"; the base has two. Say `sent` for the curator, `ts` for everything else, and write it on the head of the form.
- The shared vocabulary of `kind` (`answers`, `topic`, `name`, `pasted`): once two studies use it, it is fixed. Keep it to the four and add by appending.
- The branch and folder (A5, D4): a move later means a second history for everything that cites a path.
- The head lines of the text and the `§ work` line's form: a reader's `words` for a work block are script-made text, so the block's words must be stable, or `words` on blocks must be disallowed. The safer rule: `words` only on messages; blocks are named by their id range.

### 4. The least first version

**Already serves the two studies:**
1. The conversation per context, ids at sixteen digits (A1), contexts named by their opening record (A2), heads with the read/unparsed counts (B3), the coordinating session list (B2).
2. Answer rows and call rows for the coordinating sessions only, each call with its stored text (2,000 chars), result size, cut flag and persisted path (A6); harness rows for what it put in.
3. Four commands: `--raw ID`, `--state ID`, `--share A..B` (blind, relative times, A4), `--check MARKS` (every `words` found, every `ref` resolves, no model or date in a share).
4. The mark form with `made` and one relation per mark (B4), and the 75 `name` marks as the first file (B6).
5. The step after the backup's push, isolated (A5).
6. The pointers in the skills (B5).

**Can wait:** all workers' rows (C1), `--file-at`, `--brief`, `--report`, commit-to-agent (C2), the nearness table (C3), the second session and the sparse clone (C4), the old marks (C5), any layer above marks.

The design's own §8 agrees on most of this; the two moves are B6 in and C1 out.

### 5. The route to a memory

**Nothing here closes it.** Topics and episodes as marks with kinds of their own, `W-30` (every level names the messages it rests on), and the model-free base are exactly what an episodic layer wants: it can be made, thrown away and made again from the same ids.

**What makes it needlessly hard, and the repair:**
- A stretch across contexts has no order (B4 iv). Episodes span compactions by nature (the design's own case: what was lost at a compaction). Define an episode as a list of in-context stretches; the memory then names its ground exactly.
- `words` on script-made text (Part II.3, last point). If the `§ work` line changes form, every episode anchored on a block breaks. Anchor on ids.
- Marks away from the repository (D4) mean that "what is related shows itself" (W-28) at a message needs a fetch from another branch at each turn. Cheap (548 KB measured), but the hook or tool that does it must know the branch. If D4 lands on the branch, give the base one small index file of topic marks that the memory reads first.
- W-28 needs a lookup from a new message to related places without the words (W-27). Files and `grep` carry a few thousand marks; the design keeps W-32 open for when they do not. Nothing to do now, except not to let any study depend on a mark's position in a file.
- The 28 questions of `QUESTIONS.md` are the memory's test, and the design puts none of them into the workbench's own tests. One line in §4: "the questions of `QUESTIONS.md` that name where the answer stood come out the same by script" (W-33's test says this; the base's test list does not).

---

## Part III. Right, and to be kept where a later editor might be tempted

- **Ids from the raw record's uuid**, never a line, a minute or an ordinal. Four earlier studies pointed by line or minute and none can be joined to another. An editor will want short numbers for people; give them in the print, never in a ref.
- **Marks as originals, appended, never edited; `over` in place of a change.** The temptation will be to "fix" a wrong mark in place. Don't: the record of what a reader at a given tier found is the data of W-21.
- **Tokens on the answer's row, with why it stopped**, not on the call: 1,980 of 8,372 answers made no call, and the sum over calls overcounts by 9M.
- **No model writes into the base**, and the descriptions stand as the coordinator wrote them, not summarized (the coordinator's reasoning at 09:06 is right: a summary puts an interpretation between the curator and what happened, and costs tokens at each run).
- **The stored command text** (2.5M characters for the live session). An editor will cut it for size; it is what W-33 rests on, and the one thing the raw step cannot give quickly.
- **Workers' calls on demand**, not in the base: the largest study read 283,429 calls with a script, and nothing is lost.
- **Contexts as the unit**, with the head saying how each began and ended.
- **No database and no fourth layer**; topics are marks.
- **The key outside the repository**, and no prompt naming it; readers that describe and do not sort; checkers of another model; no expected answer in a prompt (study-failures). These are the hard-won practices of §9; keep them with the data.
- **The numbers of §4 as the base's regression test** at each change of the script: the harness changes its form without a word, and 466 of 499 messages went missing once.
- **"No caveat that is obvious"** (09:12): the text's head has none; keep it so.
- **The second sentence of W-14, "a second run gives the same"**, as the test that decides whether a thing is base or mark. It is the cleanest line in the requirements.
