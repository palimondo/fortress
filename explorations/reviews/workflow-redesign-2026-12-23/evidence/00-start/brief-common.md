# Common part of the research briefs: the climb batch workflow, before its redesign for speed

You work in the Fortress revival, repository /home/user/fortress. Load the `fortress-repo` skill first; its records part says how to query the record.

WHAT IT IS FOR. The curator, Pavol, who directs the work, wants the climb batch workflow made faster. His words of today, dictated, slips repaired: "For the redesign of the workflow to speed it up, run as many archeology and technical research processes as you need to establish solid ground for what we did, changed, and how. Not just last batch, but each evolution of the workflow at crucial points. So that you have full context for constraints of the design. I worry you'll accidentally break a working system out of ignorance."
So the product is the list of the design's constraints, each with the reason that it exists, before anyone changes anything. A part of the workflow that looks slow or odd may be the answer to a failure that nobody remembers. Find that failure, or say that you looked where and found none.

THE WORKFLOW. explorations/coordinator/climb-batch-workflow.js, its manual climb-batch-workflow.md beside it, the coordinator skill's references/batch.md, the gate's part of the fortress-repo skill (references/gate.md), and the runners under explorations/coordinator/tools/. Its ancestors: ladder-workflow.js, repair-batch-workflow.js and batched-climb-plan.md in explorations/coordinator/. Its runs: explorations/compile-ladder/climb-batch-*/, each with a RECORD.md and a gate/summary.txt, and explorations/reviews/batch-*-review.md.

FOR EACH CONSTRAINT THAT YOU FIND, give:
- what the workflow does today, at file:line;
- why: the event, the measurement or the decision that put it there, with the commit, the report's section, or the transcript message with its UTC time, quoted in a line or two. Mark a reason that you inferred as inferred;
- whether the reason still holds today, by the evidence, and what changed since if it does not;
- what would break, and how it would show, if the part were removed, moved or run beside another part: a red gate, a false green, a lost result, a stopped machine, or nothing;
- hard (it cannot run otherwise), soft (a cost or a risk to weigh) or leftover (the reason is gone and nothing uses it).

SOURCES. Git first (`git log --follow -S'words' -- FILE`, `git show COMMIT`), then the record (`facts-extract.sh 'index:WORDS'`), then the transcripts: /home/user/fortress-transcripts-blinded (branch transcripts-blinded, from 2026-09-08, folders `*.jsonl.parts/`), the branch origin/transcripts before that date, and the live session /root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl. For a transcript search launch a Sonnet scout (Agent tool, model sonnet) that returns exact words with times. The curator's words are only in messages that he typed: check-ins, agent messages, notifications and compaction summaries are not his. A report's claim is evidence to check at its source, not a source.

LIMITS. Read only, apart from your report: start no build, suite, program or timing, and change no script. Other workers land on main. Other research workers work beside you, each on one subject: the timeline of his words and of the choices; the gate; the stages around the gate; what went wrong; the time of each stage in every batch. Where a finding belongs to another subject, name it in one line and leave it.

THE REPORT goes to the file that your brief names under explorations/reviews/workflow-redesign-2026-12-23/, written with a Bash heredoc with a quoted delimiter. First a page that a reader takes in alone, in plain short sentences, no tables, no coined labels; then the constraints, one after another; then what you looked for and did not find; then the questions that only a measurement would settle, each with the smallest measurement that would. Propose no redesign. Where you see that two parts are independent, say so as a finding, with its evidence. Begin the file with an HTML comment that says in one sentence what it holds. Add its line to explorations/coordinator/INDEX.md. Commit both by path and push by the skill's committing part, others' commits brought in first. No model name in a commit or a report.
Your final message: at most 2,500 characters, the constraints that matter most, hard ones first, then the leftovers.

ADDED at 03:50 UTC, for every research worker. An earlier study of the same subject is on file, and no brief named it: explorations/coordinator/process-engineering/README.md, "Done", lists it. Use its results and its tools before you work anything out again, and say where your evidence differs from it:
- cache-sharing.md: why sharing the build between worktrees was called impossible for two weeks, and how it was found; build-cache-exploration.md (in explorations/coordinator/): the seeding as built;
- batch-redesign.md: the workflow's redesign after climb batch 10, what was taken and what was not, and the six designs that it came from (design-batch10-*.md, design-pricing.md);
- build-efficiency.md, suites-at-four-threads.md, harness-cache-cost.md, testing-practices.md: the builds, the suites and their caches, measured;
- labor.md, checking-roles-cost.md, skill-effect.md: the roles and their cost;
- tools/transcript-study/: the scripts that read times, tokens and roles out of the transcripts, for any batch;
- explorations/coordinator/postmortem-2026-09-29/characterization.md: each batch's spend by stage.
For quotes from a transcript: give each its session, its UTC time and its message, so that a script can print the whole passage; the script goes into your evidence folder, or cite one that exists.

ADDED at the curator's word: "Sources.md should tell it where things in skills come from, so that you're not in a wild goose chase!" Every rule of the skills has its source written down: the decision, the report, the commit or the message with its time. So for a rule of the workflow, of the gate or of the builds, look there before you search git or the transcripts:
- .claude/skills/coordinator/references/sources.md: "references/batch.md", "references/delegating.md", and the "Changes of <date>" sections, which grep finds by the rule's words;
- .claude/skills/fortress-repo/references/sources.md: "gate.md", "worktrees.md", "build-and-caches.md", "session.md" and "tests-running.md" near the top, the same names again under "The rewrite of 2026-10-08", "P-103's gate, 2026-11-24" on step 7, and the section of each climb batch's landing.
Both are long: grep them, never read them whole. An entry's numbers P- and F- lead on: `facts-extract.sh 'history:P-103'` prints his words behind a decision and their times.
Three more workers now make from them, from INDEX and from the manual's own notes a catalogue of the existing documents and of each rule's source, in explorations/reviews/workflow-redesign-2026-12-23/evidence/00-start/: rules-of-the-workflow.md, rules-of-the-gate-and-builds.md and documents.md. Use them once they are there.
