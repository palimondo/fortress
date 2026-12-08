<!-- The analysis of the report-file refusal, 2026-12-08, for the curator: Claude Code's Write tool refuses a subagent's write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, every time, since at least 2026-09-20; how the batch machinery and the coordinator skill adapted, what each way forward costs, and the words of the coordinator skill's bullet that carries the curator's rule. Written by an Opus headless session from the Sonnet scout's evidence, `explorations/coordinator/process-engineering/evidence/report-file-refusal-2026-12-08.md` (cited below as "the evidence"). -->

# The report-file refusal: the analysis, 2026-12-08

The question is the curator's, 2026-12-08 at 20:11 UTC (the evidence, section 4): "if this is a recurring problem, we should try to analyze the root cause". His rule, 20:05 UTC (`068cffe8b5`): a worker writes its report to a file and commits it, and its final message is a short version of it.

The short answer:

- The refusal is not rare. It is certain for one kind of call. Claude Code's Write tool refused all 186 subagent Writes of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, from 2026-09-20 to 2026-12-08.
- It is not a fault of this repository, of a model, or of the permission mode. The text and the name pattern are in the Claude Code binary.
- It cost steps, not reports. The batch machinery and the coordinator absorbed it, so the curator saw reports arrive. That is why he remembers it as rare.
- A headless session is not a subagent. The refusal does not reach it. This file is the proof: this session wrote it with the Write tool (section 2.3).

## 1. What happened

### 1.1 How often workers wrote report files

- Git holds 337 files under `explorations/` whose name starts with `REPORT`. 312 of them are `REPORT.md`. 306 commits added a `REPORT.md`, on 59 dates, from 2026-09-08 to 2026-12-08. 224 of the 337 are rung reports of climb batches, `explorations/compile-ladder/rung-*/REPORT.md` (the evidence, 1.1).
- The transcripts hold 4,198 subagent transcripts from 2026-09-09 to 2026-12-08: 2,732 Workflow agents and 1,466 Agent-tool subagents (the evidence, 1.3).
- Subagents made 458 attempts to write a report-like file:
  - 186 Write calls on a name of the pattern. All 186 were refused.
  - 15 Write calls on a report-like name outside the pattern, such as `library-findings-explained.md` or `probe-export-check-REPORT.md`. All 15 succeeded.
  - 257 Bash commands, a heredoc or a redirect, to a name of the pattern: 203 by Workflow agents, 54 by Agent-tool subagents. None was refused.
- Main sessions made 14 Write calls on a name of the pattern. All 14 succeeded (the evidence, 1.3).

So about 4 in 10 of the subagents' attempts used the Write tool on a name of the pattern, and each of those was refused.

### 1.2 How often the refusal came

All figures are from the evidence, its summary table and section 2.5.

| Cut | Refusals |
|---|---|
| All | 186, plus the scout's own live check on 2026-12-08 (the evidence, section 5) |
| Kind of worker | Workflow agents 131, Agent-tool subagents 55 |
| Tier | Opus 182, Fable 3, Sonnet 1 (and the scout, Sonnet) |
| Tool | Write 186. No Edit, no Bash |
| File name | `REPORT.md` 168; `report.md` 3; `REPORT-draft.md` 3; `summary.md` 2; `report_template.md` 2; one each of `report-template.md`, `report-notes.md`, `report-head.md`, `report-draft.md`, `findings.md`, `REPORT-v2.md`, `REPORT-text.md`, `ANALYSIS.md` |
| Folder | Any: worktrees, `tmp/`, the scratchpad |
| Month | September 57 (56 Workflow), October 106 (75 Workflow), November 13, December 10 (all Agent-tool) |
| Claude Code version | 2.1.278 to 2.1.339, 34 versions |
| Permission mode on the lines | none on all 186 |
| Session | `fe616d40` 183, `0271871b` 2, `925d7fbd` 1 |

- The first refusal is at 2026-09-20T06:47Z, version 2.1.278. The last Workflow refusal is at 2026-10-31T13:35Z. Since then, only Agent-tool subagents were refused: 23 times in 38 days.
- After the refusal, 184 agents ended with their final message. One wrote its sibling `record.md`, and one ran a `grep`. No agent tried another name. No agent wrote the report with Bash after the refusal (the evidence, summary table). The owed-rows probe said it: "I did not try another way" (the evidence, 2.3).

## 2. The root cause

### 2.1 What emits the refusal

The Write tool of the Claude Code CLI emits it. The evidence for this:

- The tool result is a `<tool_use_error>`, the Write tool's own error. The transcript holds no hook line, no permission line and no auto-mode text around it (the evidence, 3).
- The text is in the binary, once, among the Write tool's other error texts. The telemetry name `tengu_subagent_md_report_blocked` is beside it (the evidence, 3). I checked the three strings again on version 2.1.339:

      $ grep -caF 'Subagents should return findings as text' /opt/claude-code/bin/claude
      1
      $ grep -caF 'tengu_subagent_md_report_blocked' /opt/claude-code/bin/claude
      1
      $ grep -caF '^(REPORT|SUMMARY|FINDINGS|ANALYSIS).*\.md$' /opt/claude-code/bin/claude
      1

- This repository does not emit it. Its settings and hooks do not hold the text, and the launcher's settings hold no rule on `.md` files (the evidence, 3).

### 2.2 On what condition

Two conditions together, read from the counts:

1. The caller is a subagent: a Workflow agent or an Agent-tool subagent. Main sessions wrote 14 such names and were not refused.
2. The file's base name matches `^(REPORT|SUMMARY|FINDINGS|ANALYSIS).*\.md$`, case-blind. All 186 refused names match it. None of the 15 report-like names that succeeded matches it.

Nothing else fits. Tier, version, folder, permission mode and worker kind all vary across the 186 refusals. The rate is 186 of 186, so the refusal is not intermittent.

The guard is on purpose. It has its own message, its own telemetry name ending in `_blocked`, and its own name pattern. Its message tells the agent what to do: "Include this content in your final response instead." It guards against a subagent that leaves a report file where its parent wanted text. It cannot see a brief that asks for the file.

### 2.3 What this session showed

This session is a headless session. `ps` shows its launch line:

    claude -p --model opus --effort xhigh --session-id ab48f15f-1f9f-48e5-b6e6-793eba6e3441 --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json ...

It wrote this file, `report-file-refusal-2026-12-08.md`, with the Write tool. The name starts with `report` and ends in `.md`, so it matches the pattern. The Write succeeded. So a headless session is not reached by the refusal, as condition 1 predicts.

### 2.4 What the evidence leaves unknown

- The code that applies the pattern. The binary is compiled. Only the counts show that the pattern is tested on the base name, and only for subagents.
- Whether a flag that the CLI reads at run time turns the guard on. The strings do not show it.
- The version that brought the guard. No subagent Write of such a name appears before 2026-09-20, so the transcripts cannot tell (the evidence, 6).
- Whether an Edit of an existing `REPORT.md` by a subagent is refused. The evidence counts no Edit attempt.
- Whether a later version extends the guard to Bash. Nothing in the evidence shows a plan, and nothing rules it out.

### 2.5 Why the curator remembers it as rare

The count says frequent: 186 refusals in 80 days, 163 of them in the first 42. The curator's memory is still true of what he saw:

- The refusal shows only in the subagent's transcript and in a Workflow run's journal. The curator reads neither.
- In the cases that the evidence traces, the text went on to the tree: the skeptic wrote it from the journal, the worker wrote it by heredoc, or the coordinator saved it. Reports kept arriving.
- 57 commits say "The worker's report and record, from the run's journal". They are on batch branches, not on `main`. On `main`, only 14 commits say that the harness refused (the evidence, 1.2).
- The heredoc rule of 2026-10-31 ended the Workflow refusals. After it, the rate fell from about 4 a day to about 4 a week, spread over different Agent-tool workers.
- On 2026-12-08 it became visible. Three of the coordinator's own Agent-tool workers were refused in one day, and the coordinator saved their reports by hand in the main conversation. Then the refusal entered the coordinator skill.

So the refusal is not rare. Its cost was hidden.

## 3. How the rule came about, and the adaptations

### 3.1 The batch machinery

1. **The journal fallback** (`3c36c7ba19`, 2026-09-29). A Workflow worker's result carries `reportText` and `recordText`, the full texts, word for word (`explorations/coordinator/climb-batch-workflow.js:607`). The skeptic writes a missing `REPORT.md` and `record.md` onto the branch from the journal, with `journal-text.py`, and commits them alone (`climb-batch-workflow.js:672-676`). The gather has the same commands as a last fallback (`climb-batch-workflow.js:999-1012`).
   - Cost: the worker writes each text twice, in the file and in its result, so the output of those two texts doubles. Each skeptic gets one more step and, when the file is missing, one more commit: 57 such commits from 2026-10-09 to 2026-10-31.
2. **The heredoc rule** (`7abc5c21c8`, 2026-10-31 17:07Z). A worker writes `REPORT.md`, `record.md` and a decision record "through a Bash heredoc or a script, not the Write tool" (`climb-batch-workflow.js:545`, used at `:597`; manual `climb-batch-workflow.md:119`). Its cause is `reviews/batch-24-review.md`, finding 5.
   - Cost: small in tokens. It ended the Workflow refusals: none after 2026-10-31T13:35Z. But it goes around the guard (section 4.1), and it rests on a gap that any version can close.
3. **Two wrong statements** in the script and its manual:
   - They give the cause as one batch: "the harness refused the Write of REPORT.md to four of climb batch 24's seven workers" (`climb-batch-workflow.js:543-545`, `climb-batch-workflow.md:119`). The cause is general: every subagent Write of such a name.
   - They say "the harness often refuses a worker's write of REPORT.md and record.md" (`climb-batch-workflow.js:607,672`; manual `:120`). For `REPORT.md` by the Write tool, it is always. For `record.md`, it is never: the name does not match the pattern, no refusal of `record.md` is among the 186, and agent `af602ddc3` called Write on `record.md` right after its `REPORT.md` was refused, with no refusal (the evidence, summary table).

### 3.2 The coordinator skill's rule

- 2026-12-08, 16:20Z and 16:23Z: two Agent-tool probes were refused. The coordinator saved both reports (`47890c4b99`) and asked the skill writer for a rule (the evidence, 4).
- 16:51Z, `06a75965cd`: the skill writer added the bullet to `.claude/skills/coordinator/references/delegating.md`, "What a brief holds". The worker returns its report in its final message, and the coordinator saves it. Its source line cites only the two refusals of that day (`.claude/skills/coordinator/references/sources.md:568-575`).
- 16:57Z, `979ac74797`: the cold read made the rule general: "no report file, also where the brief names a probes folder" (now `delegating.md:53`).
- 20:05Z: the curator's rule, the opposite (`068cffe8b5`).

What the rule did not know: the 185 earlier refusals, the batch manual's heredoc rule of 2026-10-31, and the batch-24 review. It took the guard's own message as the rule.

Its costs:

- It contradicts the bullet just above it, `delegating.md:52`: "The worker commits and pushes its own report and work".
- It contradicts `fortress-repo`'s `references/committing.md:12`: a probe commits its patch, report and programs in the probes folder that the brief names.
- Each report passes through the coordinator twice: once as the worker's result that the coordinator reads, once as the Write that it emits. `delegating.md:52` itself says that such work "wastes your context and only adds steps that can fail".
- The worker's final message must hold the whole report. The curator wants it short.
- A report waits in the coordinator's context until it saves it. A stop or a compaction before the save leaves it only in the worker's transcript.

## 4. The ways forward, weighed

### 4.1 The worker writes its report with Bash, not the Write tool

- **The guard.** It goes around it. The guard is on purpose (section 2.2), and its message says to put the content in the final response. Bash is not guarded today, but the guard's subject is report files, not one tool. A brief that orders a heredoc in advance plans the way around.
- **Cost.** The lowest. 257 such writes, none refused. The batch has used it since 2026-10-31.
- **Risk.** A later version can extend the guard to Bash with no notice. Then every worker that depends on it fails at its last step. Agents also obey the refusal: 184 of 186 stopped and did not look for another way.
- **The curator's rule.** Met in full.

### 4.2 The worker runs as a headless session

- **The guard.** It does not go around it. A headless session is a main session, and the guard's condition is a subagent caller. The guard's purpose, getting text back to a parent conversation, does not apply: the session's parent is a shell. 14 main-session Writes and this session's Write show it (2.3).
- **Cost.**
  - The coordinator launches it through Bash: `claude -p` with `--session-id` and a new UUID (`delegating.md:34`), the tier, the effort and the tools (the launch line in 2.3).
  - It runs in the background with a log, and Bash tells the coordinator when it ends.
  - A follow-up is `--resume <id>` within the hour, not `SendMessage` (`delegating.md:64`).
  - A tier other than Opus or Fable needs `FORTRESS_HEADLESS=1` (`delegating.md:33`).
  - The coordinator already runs headless sessions: the writer streams, the Fable 5.1 workers (`delegating.md:16,22`), and this session.
- **Limit.** A Workflow agent is always a subagent. This way does not reach the climb batches.
- **The curator's rule.** Met in full: the worker writes and commits the file, and its final message is short.

### 4.3 The report file gets a name outside the pattern

- **The guard.** It goes around it by its letter. The pattern is the guard's test of what a report file is. A name picked to pass it is the same act that `fortress-repo` forbids for `.gitignore`: "Do not rename a file to get it past `.gitignore`".
- **Cost.** It breaks the convention of 312 `REPORT.md` files, of the batch script and its tools, and of the briefs that name `REPORT.md`. A later version can widen the pattern.
- **The curator's rule.** Met, under another name.

### 4.4 The parent saves the report from the final message

- **The guard.** It obeys it exactly. This is what the message asks for.
- **Cost.** Section 3.2's costs: the coordinator's context takes the report twice, adds a commit, and holds the report at risk until the save. A script could copy the final message from the subagent's transcript byte for byte, as `journal-text.py` does for a Workflow journal. That saves the second pass, but not the first.
- **The curator's rule.** Not met. The worker does not write or commit the file, and its final message is the whole report.

### 4.5 For a Workflow agent: the full text in its result, the file written from the journal

This is the batch's fallback of 3.1, used alone, without the heredoc rule.

- **The guard.** It keeps to its purpose. The worker returns its findings as text. A tool then copies that text to a file, and the guard does not cover a tool's copy.
- **Cost.** The worker writes each text once, in its result, so the output is lower than with the heredoc plus the fallback. Each rung gets one more commit by its skeptic, as from 2026-10-09 to 2026-10-31.
- **The curator's rule.** Met in part. The file is written and committed in the run, but by the skeptic, not by the worker.

### 4.6 What I recommend

- **An Agent-tool worker whose brief asks for a report file:** run it as a headless session (4.2). It is the one way that meets the curator's rule and goes around nothing.
- **A worker that only returns text,** such as a Sonnet scout that fetches exact words: keep it on the Agent tool, with its answer in its final message. No file, so no refusal.
- **A Workflow agent:** this is the curator's to decide (Questions, below). Today's batch machinery uses 4.1 and keeps 4.5 as a fallback.

## 5. The wording

### 5.1 The bullet

It replaces `.claude/skills/coordinator/references/delegating.md:53`. It does not open like the bullet after it ("For an Agent-tool worker: ..."):

> - A worker that owes a report writes it to a file, commits it, and gives a short version in its final message. Run such a worker as a headless session. Claude Code refuses every subagent's Write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, but not a headless session's (`explorations/coordinator/process-engineering/report-file-refusal-2026-12-08.md`).

### 5.2 What must change with it

- **`delegating.md:52`.** No change. With the new bullet, it agrees again: the worker commits its own report.
- **`.claude/skills/coordinator/references/sources.md:568-575`.** The source line of the old bullet. Replace it with one that cites this report and the evidence file: 186 refusals of 186 subagent Writes on the pattern, 2026-09-20 to 2026-12-08, the text and the pattern in the binary, and this session's Write.
- **`fortress-repo`'s `references/committing.md`, "What to commit".** Add one line for a worker that meets the refusal anyway, for example one launched by the Agent tool by mistake: "If the Write tool refuses your report file ('Subagents should return findings as text'), put the whole report in your final message, and say that the file is not written." This keeps a worker inside the guard. Line 12, a probe's report in its probes folder, stays as it is.
- **`climb-batch-workflow.js:543-545` and `climb-batch-workflow.md:119`.** Whatever the curator decides, correct the cause. It is not "four of climb batch 24's seven workers". It is every subagent Write of a `.md` file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS.
- **`climb-batch-workflow.js:607,672` and `climb-batch-workflow.md:120`.** Correct "often refuses ... REPORT.md and record.md". The Write tool always refuses `REPORT.md` to a subagent, and never refuses `record.md`.
- **The batch script's heredoc rule, `climb-batch-workflow.js:545,597`.** It stays or goes by the curator's decision below.

## Report items

### Defects

- `explorations/coordinator/climb-batch-workflow.js:543-545` and `explorations/coordinator/climb-batch-workflow.md:119` state the cause of the refusal as one batch's four workers. The run that shows the true scope is the evidence's count: 186 of 186 subagent Writes on the pattern refused.
- `climb-batch-workflow.js:607,672` and `climb-batch-workflow.md:120` say that the harness "often" refuses `record.md`. No refusal of `record.md` is among the 186, and agent `af602ddc3` called Write on `record.md` after its `REPORT.md` was refused, with no refusal (the evidence, summary table).
- `.claude/skills/coordinator/references/delegating.md:53` contradicts `delegating.md:52` and `fortress-repo`'s `committing.md:12` (section 3.2). Its source line, `.claude/skills/coordinator/references/sources.md:568-575`, rests on two refusals of 186.

These are faults of the skill text and the batch script, not of the original tree. They need no ledger row.

### Sentences of the specification made false

None. This work changes no code.

### Decisions

- **I recommend the headless session for an Agent-tool worker that owes a report file (4.6).** The alternatives were Bash (4.1), a new name (4.3) and the parent's save (4.4). The evidence: the guard's condition is a subagent caller (2.2), and this session's Write succeeded (2.3). No decision of the curator covers the choice of means. I acted on his rule of 20:05Z as the goal.
- **I judged that a Bash write and a renamed file go around a guard on purpose, and a tool's copy of returned text does not (4.1, 4.3, 4.5).** The evidence: the guard's own message, telemetry name and pattern (2.1, 2.2). Another reading treats the guard as aimed at the Write tool only. Then 4.1 is not a way around it. I did not act on that reading, since the message speaks of report files, not of a tool.
- **I did not open the 186 transcripts or the binary beyond three string counts.** The brief said to work from the evidence. The counts in this report are the scout's.

### Points to report

The brief names none.

### For FACTS

- **The fact.** Claude Code's Write tool, versions 2.1.278 to 2.1.339, refuses a subagent's write of a `.md` file whose base name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS, case-blind, with "Subagents should return findings as text, not write report files". It applies to a Workflow agent and an Agent-tool subagent. It does not apply to a main session or a headless `claude -p` session, and not to a Bash write.
- **Its limits.** The condition is inferred from counts; the compiled code is not read. Edit is not tested. The version that brought it is not known. A later version can change it.
- **The choice that a later worker would get wrong without it.** Briefing an Agent-tool worker to write `REPORT.md` with the Write tool, or reading a refusal as a fault of this repository, a model or the permission mode.
- **The numbers.** 186 of 186 such subagent Writes refused, 2026-09-20 to 2026-12-08. 0 of 15 report-like names outside the pattern refused. 0 of 14 main-session Writes on the pattern refused. 0 of 257 subagent Bash writes refused.
- **Defects.** Section "Defects" above: the batch script's and manual's stated cause, and the coordinator bullet.
- **Its evidence.** The evidence file, sections 1.3, 2.4, 3 and 5. The three `grep -caF` counts on `/opt/claude-code/bin/claude` in 2.1. This session's Write of this file in 2.3. It is not a property of the original tree; it is a property of the tool that the work runs in. Whether it belongs in FACTS or only in the skills is for the rewrite to decide.
- **The detail.** Sections 1 and 2 of this report.

### Commands

- The launch line of a headless worker, from `ps -o args -p $PPID` in this session (2.3): `claude -p --model opus --effort xhigh --session-id <new UUID> --permission-mode acceptEdits --allowedTools Read Edit Write Glob Grep Bash Skill --output-format json '<prompt>'`.
- `grep -caF '<text>' /opt/claude-code/bin/claude` counts a string in the CLI's binary (2.1).

### Rules for the skills

- A worker whose brief asks for a report file runs as a headless session (5.1). Evidence: 2.2 and 2.3.
- A worker whose Write of a report file is refused puts the whole report in its final message and says that the file is not written (5.2). Evidence: the guard's message, 2.2.
- A rule that answers a harness error cites the error's full count in the transcripts, not the cases of one day. The bullet of 16:51Z cited 2 of 185 earlier refusals (3.2).

### Questions for the curator

**How a Workflow agent writes its report.**

- **The question.** A climb batch's worker cannot be a headless session. Should it keep writing `REPORT.md` and `record.md` by Bash heredoc, which goes around the guard, or return the texts in its result and leave the file to a tool?
- **The sources.**
  - Your rule, 2026-12-08 20:05Z (`068cffe8b5`).
  - The guard's message, in Claude Code 2.1.278 to 2.1.339.
  - The heredoc rule, `7abc5c21c8`, 2026-10-31 (`climb-batch-workflow.js:545,597`; `climb-batch-workflow.md:119`).
  - The journal fallback, `3c36c7ba19`, 2026-09-29 (`climb-batch-workflow.js:607,672-676,999-1012`).
- **The solutions.**
  1. Keep the heredoc and the fallback (4.1 with 4.5). Your rule is met in full. The batch goes around the guard. It breaks with no notice if a version extends the guard to Bash. Each worker writes its texts twice.
  2. Drop the heredoc; the worker returns the texts and the skeptic writes them from the journal (4.5 alone). The guard is kept. Each worker writes its texts once. Each rung's skeptic makes one more commit. Your rule is met in part: the skeptic, not the worker, writes the file.
  3. Keep the heredoc, and drop `recordText` from the result. `record.md` is never refused (3.1), but the gather and the repair rounds also read `recordText` (`climb-batch-workflow.js:999-1003`), so this needs a check of those uses first.
- **The current behaviour.** Solution 1 keeps it.
