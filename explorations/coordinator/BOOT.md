<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 16:50 UTC on 2027-01-02, for the compaction that the curator announced at 15:49. The note before it: `git show 114243679a:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 16:50 UTC on 2 January 2027** (one hour later his time).

## 0. The boot: the light one, and then the trial

His words, 15:49 UTC: "I think we should compact after I read the page is designed so that you can start launching the trial." At the last boots: "only openings of facts and positions (no full F&Ps)".

Both skills with the Skill tool. Then, in one go:

    cd /home/user/fortress; T=explorations/coordinator/tools
    $T/model-now.sh; tail -1 /home/user/fortress-transcripts-blinded/.backup.log; uptime -s; date -u; git log --oneline -8
    $T/positions-facts.sh --openings        # then --part 2 and --part 3, each in a call of its own; no --grounds
    python3 -c "import re
    for l in open('explorations/coordinator/POSITIONS.md'):
        m=re.match(r'^- (P-\d+) (\*\*.+?\*\*)',l)
        if m: print(m.group(1),m.group(2).strip('*'))"
    sed -n '/^- \*\*States/,/^### /p' explorations/coordinator/PLAN.md | cut -c1-600
    awk '/^## The way to the next batch/{p=1;print;next} /^## /{p=0} p' explorations/coordinator/PLAN.md | cut -c1-700
    awk '/^## /{p=0} /^## Held in chat \(2027-01-01\)/{p=1} p' explorations/coordinator/HELD.md | cut -c1-230

And `references/delegating.md`. **Then, for the trial, before you say a word about it:** `explorations/coordinator/process-engineering/workbench/arcs/DESIGN.md` whole, and `arcs/evidence/his-words.md`, his words on the arc in order of time. Without them you lost the thread three times on 2 January, and he had to bring you back: "You are just doing mad-libs."

Each fact, decision and held point is read whole before you act on it. `record.md` and `records.md` before the record is written or searched.

**What the last context cost:** some 590K tokens when this was written, 12 hours after the boot. A clone took some 0.1 points of the week at the end, five times as much as early in the context: each one reads all of yours again at every step. So ask for the compaction at about 400K.

## 1. Where the talk stands, and the first thing to do

**The arc is being designed, and the trial comes next.** An arc is a level of the workbench's memory: script cuts the conversation out of the transcript, lenses and annotations mark it, a model writes episodes from it, and from the episodes the arcs, one for each subject through all the months. Each level is made from the one below and points down to it by IDs. The design is the third draft, with everything that he said since: https://claude.ai/artifact/XB2kGpjQCUs1nfjo56VUtY (made by `arcs/reports.py arc-design` from `arcs/DESIGN.md`).

**He read the page from 15:49 UTC on and commented on it nine times** (16:03 to 16:48). One clone answered in the threads and took all of it into the design. **The page on the net is still the one of 15:42**, so that the text does not change under him. When he says that he is through: publish `explorations/coordinator/pages/arc-design.html` at the link, then tell him what changed.

**Then the trial, by DESIGN.md, section 6.** His go: "so that you can start launching the trial" (15:49 UTC), after his reading and the compaction. Cost told him in the chat: 2.3M tokens, and in the threads 2.6M, a little over half a percent of his week. His offer of "2x usage" ends on 4 January at 00:00 UTC, and the same work then takes twice the share: start at once. In this order:
1. **The leak first:** his comments on a page, when a clone takes them, never reach the conversation, so no annotation and no episode knows of them (`HELD.md`, 7:06 UTC; DESIGN, section 5).
2. The one-time script for the schema: the same field names on all levels, `start` and `end` as two times in the form of the transcript's `timestamp`, the folder for the year.
3. The commands for writing and reading an arc, the gatherer that draws the context by the marks (`arcs/evidence/context-by-marks.py` is its trial), the check of the pointers.
4. The first trial: the process writes the episode on the newest talk; Sonnet and Haiku check the sources; the process mends the arc of 1 January (`6cd821de48`) by itself.
5. The second: FACTS once more, and the boot beside it. **He sees the result before there is another arc.**
6. Offered by you and not answered: the associative memory, a script that brings up at each message of his what is on file on its subject, moved forward to right after the first trial.

What builds goes to fresh Opus workers with DESIGN.md as their ground, and its text stays his: a change of the form goes to him.

**What the design rests on, his words of the day:** the hierarchy and "the hierarchical drill down nature" (08:50); arcs "over different aspects of the record together" that "still fit your memory" so that "you have the full picture", and "I want you then to write the improvements to the skills from" that position (10:31); IDs that speak, "the ids be semantic", with `#` for a named part (11:08); every level through its scripts (14:55); the check of the pointers by a cheap model, and a wider context drawn by scripts at a conflict (15:05, 15:20); the second turn for the episode's writer (15:26); no list of words, and the marks of a summary only if there is a use (15:3x); the open points from `marks.py --owed` and the inventory (15:42). In the page's threads: an arc "must be rock solid"; the prompts are run again in place of a mending by hand; years as folders; halfway to ASD-STE100; no names of our own where the transcript has one; no episode and no arc defines a term.

## 2. What else was done on 2 January

- **The page of skill changes is made as he asked,** the frozen page's form and only what changed since the rewrite: https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC (`pages/skill-changes.py`). The workers' texts have one too: https://claude.ai/artifact/9DfU95t2RdjRPRbe3e3zEm (`skill-changes.py workers`). **To publish:** the first one was made anew at 16:25 UTC with the new lines on measuring and is not published.
- **The push of a batch, his yes:** a rung with a step against his word waits alone on its branch, and the rest lands (`3e68745b19`, mended after a cold read in `033273f4af`). No batch has run with it.
- **The 17 restored rules,** at his "just do it": three kept, four in principles, ten out (`1b1fdec804`).
- **Step 4, points 1 to 3, landed** at his go of 06:26 UTC: another question for a new fact, two programs for gone names and line numbers, the briefs of the planner and both reviews as files. Point 4, a comparison before each launch, is out: "We fix our process. This will serve no purpose."
- **The synthesis on FACTS** stands on https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke. He found the page "okay-ish" and too narrow, and that led to the arcs.
- **The skill names the workbench now:** conversation, annotations, lenses by name, episodes, arcs, open points, and the commands for them stand in `analysis.md`, "Finding out what happened". A brief for work on the workbench points there.
- **The accounting is mended:** `workbench.py --week`, `--week FROM TO`, `--week --fit`, `--transcripts`. It knows the weeks with the offer and without, counts every session and the probe session, and meets 34 of his usage pages within 0.75 points. Estimates come from a like job (`--week FROM TO --grep`). Not told him yet: on the probe session he was nearly right, its main thread had dropped out of the count since 25 December, and that is mended; the script for the dates was one `jq` line of 24 December, now `transcripts.py`.

## 3. What binds you, in his words, until a skill holds it

- **Do what he asks, in the form that he has in mind, and no more.** When he asks for another version of a thing that he knows, its form is what he knows. Say back in one line what you will make, before a clone makes it.
- "Thought we would first talk about this before we jump to action." A guess of yours about a cause is talked through before anything is started on it.
- **One clone gets the fixed sentence and nothing else:** "You are a clone. Finish the ask and inform the main coordinator." A question of its own is "for splitting one prompt of mine into several clones only" (03:50 UTC).
- While he comments on a page, one clone takes the comments and answers there, and the chat gets only ".". Comments on a page are no sign of the wall of text.
- The sign for the wall of text is written once, when you begin to hold, and not again until he is done and it begins anew: "It was supposed to be a marker for when you enter the holding pattern, emitted once." (04:22 UTC, 2 January). The hook `reads-back.py` may ask for it again; then leave it out, and have the hook and the skill's sentence say "once".
- What he has answered himself is not handed back to him as a choice: "Not helpful. Use logic!"
- No message and no page says that nothing waits for him, that no work needs his answer, or that he need not read.
- His style, for everything that he hears: `process-engineering/workbench/arcs/plain.md` shows what he refuses. Don't order a worker's whole text back into your context.
- A message to the probe session goes by `create_trigger`, without asking him (`cloud-container`, `references/sessions.md`).
- "The guiding principle of the rewrite is sharpening the principle, not adding if-else rules". No new boxes and no new names.
- A condition that he sets on a proposal is checked before you say that it is met.

For the skill writer's next task, all on the held list: loading both skills before a compaction that he asks for; an answer that stands before a Stop hook is not repeated; the agents that get his messages; four rules from the study of the unused code.
- **A clone, or a worker?** What needs the talk goes to a clone. A job that stands on its own, such as building a tool from a written design, goes to a fresh Opus worker, which costs a third of a clone in a full context.
- **Before you propose or explain something on a subject of his, ask the workbench for his words on it:** `marks.py --who curator --about 'WORDS'` takes four seconds. On 2 January you proposed a timeline, a list of open points and a list of words that he had settled, ordered or seen through before.
- **Times come from `date -u`,** never from a guess: four wrong ones stood in the record on 2 January.
- Costs go to him in points of the week and tokens, never in dollars.
- "But let's stop this. It doesn't matter.": a small difference that he waves off is dropped at once, by the workers too.

Also for the skill writer: 15 words that the episodes use all the time have no entry in a glossary, among them boot, compaction, held list, FACTS, POSITIONS, annotation and workbench (`HELD.md`, 16:47 UTC).

## 4. The way to the next batch

His order, as you heard it at 10:31 UTC; he confirmed the slip of the dictation and not each step: the arc's design, one arc as a trial that he sees, the arcs on the rest of the record, you load them all and talk until you have the full picture, from there you write the improvements to the skills, and then the batch is planned. `PLAN.md`, "The way to the next batch", has it with what else the plan needs: the probes' commits, the two lists of open rows in `explorations/compile-ladder/plan-47/`, item 727 before the planning, item 35 before the go if the batch takes `dispatch`.

## 5. What waits for him, one at a time, and after the trial

- **To tell him with a fitting message:** how item 703 stands (`process-engineering/next-steps-2026-12-31/two-asks.md`, 2); after it the sentence "The briefs change only at the curator's yes" goes from `tools/record-landing/README.md`. The search for `xhigh` (`HELD.md`). The rules lost in the rewrites are 28, 15 of them his, and not 35 and 20.
- **Item 727,** an ask before the planning (the same file, 1). The three questions at the end of the synthesis: the short boot as the rule, when a full pass over FACTS runs, what makes an old fact leave. Items 35, 728; R-773 (`db0f556f-00eb`).
- **The message check before he reads** (`process-engineering/nothing-needs-you-2027-01-01/BEFORE-HE-READS.md`): a hook that holds a message back; it waits for his yes. Six proposals and a trial on long contexts, https://claude.ai/artifact/HtBEDqTwQw6qtm7cuaX6X8 .
- The two sentences of section 52 and a review point for each of the ten rules that went out.
- `skills-settled.md`; whether the workflows of our process move beside the coordinator skill; review-queue items 663, 667, 692, 696, 711 (to be prepared first), 726.
- **After the critical path, his order of 1 January, 01:08 UTC** (`75e7710a-6bc7`): the systematic review of the whole flow of information. The arcs on the record are its means.

## 6. Older, not urgent

- 17 facts from beside the batches without a clarity pass (`unpassed.py --beside`). `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. `workbench.py --named Q-N` looks for settled items in the wrong file. The orientation part, 24.2K characters against his 8 to 12K.
- What parallel work costs, and why four threads run slower than one, promised on 25 December at 10:32. The three counts after the next batch (`HELD.md`). The benchmark suite, designed with him before phase 7.
- Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that."
- `clone-at-arrival.py` is on trial since 25 December, 10:03 UTC; the count is owed after about five contexts and 150 messages.

## Session

- The session runs on Opus (`model-now.sh`). The machine started at 04:08 UTC on 2 January, so the process stops at about 17:00 UTC. The week began on 1 January at 10:00 UTC; his page said 4 % at 15:46 UTC on 2 January.
- **No check-in is armed, and no run or worker of ours is under way** but the clone that takes his comments on the design page.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. GitHub: `gh api` REST only, no pull request unless he asks.
- Pages beside those named above: the changes before the rewrite, frozen, to which nobody writes, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; what the rewrite did, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR (mine) and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL (the workers'); the workers' changes up to 2 January, both periods mixed, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; the first arcs, given up as a page, https://claude.ai/artifact/GG6AnpMPUtyZMkrFuwsNzX ; how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public, with all session transcripts.
- What a safety check stopped is not run again, on no model. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`, `fortress-sealed` (the team's original tree, built).
