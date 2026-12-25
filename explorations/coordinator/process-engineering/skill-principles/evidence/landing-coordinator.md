# Landing the new coordinator skill

For whoever puts `new/coordinator/` and `delegating.md` of `explorations/coordinator/process-engineering/skill-principles/` in the place of `.claude/skills/coordinator/`. By the writer, 25 December 2026. Line numbers are those of `main` at `13dc2343aa` (01:50 UTC).

## The ground

- **The old text is that of commit `8ba00e9c91`.** What changed in it on `main` since then has to be carried over by hand: `git diff 8ba00e9c91..origin/main -- .claude/skills/coordinator ':!.claude/skills/coordinator/scripts'`. At 02:02 UTC this printed nothing. Only the scripts had moved: `marks.py` has the new form `--became`, for a thing over all parts of the talk. `references/analysis.md`, "Asking what is owed", does not name it.
- **`round-1.md` of the test was there for all three of us:** for the writer (it lay there from 01:25 UTC, the first text was committed at 01:32), for the mender after the seven readers, and for me. What later rounds teach is not in the text.
- `delegating.md` goes to `references/delegating.md`. `references/consolidation.md` and `references/pages.md` are new files. `sources.md` stays and gets its new lines from `rests-on-coordinator.md`, in the folder of this file.
- The description at the head of `SKILL.md` is the old one, word for word, by order. It says of the curator that he "decides what is committed". He refused that on 13 October (`bb481fa5-5f60`).
- Batches and record landings read this skill. So land it between two of them.

## Lines of live files that cite something that is gone

All under `explorations/coordinator/`, unless a path says otherwise.

| Line | Says | Should say |
|---|---|---|
| `climb-batch-workflow.md:60` | `references/batch.md`, "The workflow" (no agent learned Fortress) | `references/batch.md`, "Planning it" |
| `climb-batch-workflow.md:66` | `references/delegating.md`, "What a brief holds" | `references/delegating.md`, "When you write the brief" |
| `climb-batch-workflow.md:153` to 168, "After the landing: the coordinator's routing" | the steps from before the record-landing workflow, in another order | a pointer to `references/batch.md`, "The landing". Step 2, the rule of the routing, has to stay with its heading and its number: `tools/record-landing/check.md:20` and `routing.md:20` read it. Step 5 agrees with "The go" now |
| `tools/ledger-pass/README.md:19`, `:37` | `delegating.md`, "A long writing pass" | `references/delegating.md`, "How much the machine takes" |
| `tools/ledger-pass/README.md:49` | the same heading, for one landing at a time; and "from a batch's launch until it lands, no tracked file of the main tree changes" | no pointer, the README has the rule itself. By `references/batch.md`, "While it runs", the main tree is closed from the gather's start to the push, not from the launch |
| `tools/record-landing/page.md:13` | `SKILL.md`, the paragraph "**Pages.**" | `references/pages.md`. "The method", step 7, is still right. The form itself is in `page.md`, and both parts point to it |
| `tools/record-landing/README.md:82` | the line to the curator: "The curator's role and decisions" | `references/batch.md`, "What the record landing leaves to you" |
| `tools/record-clarity/resort.md:65` | question 5 of "What an entry is", for a pointer that is kept | question 1 |
| `.claude/skills/cloud-container/references/machine.md:9` | `references/delegating.md`, "The Workflow tool", for how many agents run at once | `references/delegating.md`, "How much the machine takes" |
| `.claude/skills/cloud-container/references/stops.md:39` | "the `coordinator` skill says how to rebuild it" | add: `references/pages.md` |
| `.claude/skills/cloud-container/references/stops.md:66` | an interrupt "kills the run's agents" | it ends the turn and a worker in the foreground; those in the background went on in all 25 cases since 10 December (`references/delegating.md`) |
| `HELD.md:131` | "What a brief holds" | "When you write the brief" |
| `HELD.md:173` | quotes the old sentence on a method of timing | it is one of the four things that wait for his go, in the same section |
| `HELD.md:197` | `references/record.md`, "The consolidation tools" | `references/consolidation.md`, "The consolidation tools" |
| `PLAN.md:273` | a rule of "The checker count and the distance" that puts every difference which the gate's comparisons hide on the review's list | the new text has no such rule. Look whether the line is still of use |
| `review-queue.md:646` | the record is brought in line without his word: "The curator's role and decisions" | `references/record.md`, "What an entry is" |
| `review-queue.md:1166`, `:1168`, `:1170` | what the skeptic and the judge do: `references/batch.md`, "The roles" | `batch-roles/skeptic.md`, `judge-rung.md` and `judge-tree.md`; "The roles" has only the tier now |
| `review-queue.md:1173` | a judge on Fable: `references/batch.md`, "The go" | `references/batch.md`, "The roles" |
| `POSITIONS.md:30`, P-32 | `INDEX.md` is read whole at the boot | it is searched there (his `4398634f-0793`, `f51cddc5-5969`). By `record.py`, and he hears it in a line |

Four lines in `tools/record-landing/evidence/` cite "A consolidation" and "The consolidation tools" of `record.md`. They are finished reports and stay. All other cited headings are there, and so are the numbers that others cite: "The landing", steps 2 and 4, "The method", step 7, "The pass", steps 3 and 5, and the six questions.

## Pointers to this skill in the other one

`fortress-repo` has none in its text, old or new. Its description names the coordinator skill, and that stays right. The three pointers of this skill to `fortress-repo` (`committing.md`, `records.md`, `session.md`) were looked up in the new text of that skill, and hold.

## What must go with it, or the text is wrong

- The boot note's next form: his rules that no skill holds yet, in his words, and beside the two pages of skill changes how far he has read.
- `skill-writer-brief.md:20` ("Put the condition first"), `skill-cold-read-brief.md:51` ("A gotcha that the passage leaves out") and the fourth principle of `explorations/reviews/skills-writing-principles.md` ask for the clauses that this rewrite took out. "The method", step 2, puts "What a skill holds" before the first of them. The third is his, so it goes to him.
- `workbench.py --week` lies on `wip/week-spend` alone. `references/analysis.md` says so. When it is on `main`, strike that.
- `page.md` is written for one page. Until it speaks of the page of skill drafts too, the five points under "The method" are needed.

## What `delegating.md` should get

It was not mine to change, since the test runs on it. After the test:

- To "The decisions that a brief on design has to know" (line 104): "and the nine steps, `references/road.md`". `SKILL.md`, "An ask", names them now, but a brief is written with `delegating.md` in mind.
- Beside Sonnet: it writes nothing that the curator reads. Beside a worker's follow-up question: a subagent's cache lives five minutes. `SKILL.md` has both.
- Two sentences that `SKILL.md` has as well, and both are read at each boot: that a workflow holds the lessons of its runs (line 16), and that a worker asked for faults always finds some (line 22).
- It says "the curator" where the other parts say "he". A light pass, no change of meaning.

## Gone on purpose, and perhaps missed

1. The repair batch that runs when a batch is held. It landed in September.
2. The reason that you follow instructions worse deep in a full context. A count did not bear it out. The reason is now the room, and what a compaction loses.
3. "Fork" for a design question: the Agent tool uses the word for a clone. The text says "design question".
4. What each stage of a run does, what a judge may rule, the base build: the manual and `batch-roles/`.
5. The stages of the record landing, and what to do when it stopped: its README.
6. How an item of a page is numbered, folded and dropped: `tools/record-landing/page.md`.
7. The steps after a piece of the clarity workflow, `plan.md` and `findings.md` in detail: its README.
8. What the lines of the backup's log mean (`push=failed`, `push=left`), and how to mend it: `cloud-container`, `references/hooks.md`. The texts of the alarms: the hooks.
9. How the workbench's data grow, are made anew and are locked: `DESIGN.md` and the README of `annotate/`. "Where it stands" is gone, since that work is done.
10. The usage of `record.py`, `ledger.py` and the three scripts for the ledger's health: their headers.
11. The measures of the batches until 29 September (`characterization.md`): each batch record has its own.
12. The pointer to the seven principles for writing skills: the fourth pulls against "What a skill holds".
13. Six of the seven sentences on branches on GitHub.
14. Leave to push a held batch by yourself: as the script holds today, each held push goes to him. His word of 7 November was wider (below).
15. The rule that he sees the first pieces of any new form. It stands in `consolidation.md` alone, where his words have it.

## Not decided, for the curator

- **Does a large run of Opus outside a batch wait for his go?** The text names four things that wait, and this is none of them: he hears its purpose and its cost, and Fable is asked first. For a long reading of the talk his go is asked (`references/workbench.md`), since he said so for one.
- **A held push.** On 7 November he let the coordinator push once the review finds nothing. Since 23 December the script holds a push for four reasons only, and the text brings each to him.
- **New since the old text, for his eye:** nothing of health, home or family goes into the record; what comes up from a gather to the push goes into the check-in file; a dead path in a skill is mended without the whole way.

The other places in which sentences that he approved read otherwise now: `mended-coordinator.md`, in the folder of this file. Changed since then, with the last reader's file as the ground: a "go" starts what the message asked for that he answers; the candidate principles come before the message for the go, not in it; a batch waits for the end of the record landing before it; he hears of the landing in a message of its own, also while he is away.
