<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 22:35 UTC on 2026-12-31, for the compaction that the curator asked for at 22:29. The note before it: `git show f6e9281d21:explorations/coordinator/BOOT.md`. -->

# Boot note

**OUT OF DATE since the night to 1 January 2027, until the note is written anew (07:50 his time):** sections 1, 2 and 4 tell what was. What holds now: `PLAN.md`, "The way to the next batch"; `process-engineering/workbench/arcs/README.md` (the layer is called "arc", and three arcs stand); `HELD.md`, "The probes' state for the next batch's planning" (never `probe/takes` at `705681368d`); and the ask that waits for him, step 4, `process-engineering/next-steps-2026-12-31/step-4-from-the-arcs.md`, put to him at 06:50 UTC.

**State at 22:35 UTC on 31 December 2026** (one hour later his time).

## 0. The boot: the light one, and lighter than last time

"I will start fresh after compaction and do the same light boot. And please do the diligent cloning, because I feel like you've wasted a lot of work without delegation here, and we had very little turns in the conversation." (`85dba6e7-f629`, 22:29 UTC)

Both skills with the Skill tool (loaded once more just before this compaction). Then, in one go:

    cd /home/user/fortress; T=explorations/coordinator/tools
    $T/model-now.sh; tail -1 /home/user/fortress-transcripts-blinded/.backup.log; uptime -s; date -u; git log --oneline -8
    $T/positions-facts.sh --openings        # then --part 2 and --part 3, each in a call of its own; no --grounds
    python3 -c "import re
    for l in open('explorations/coordinator/POSITIONS.md'):
        m=re.match(r'^- (P-\d+) (\*\*.+?\*\*)',l)
        if m: print(m.group(1),m.group(2).strip('*'))"
    sed -n '/^- \*\*States/,/^### /p' explorations/coordinator/PLAN.md | cut -c1-600
    awk '/^## /{p=0} /^## Held in chat \(2026-12-29\)/{p=1} p' explorations/coordinator/HELD.md | cut -c1-230

And `references/delegating.md`. The held list stands there by the first words of each point: print a point whole when its matter comes up. `references/record.md` and `records.md` are read before the record is written or searched, not at the boot. PLAN's "Where we stand" is read when a batch is planned. Each fact and decision is read whole before you act on it.

**Where the last context went:** 126K stood there before the first step, 211K after the boot, 460K at the end, in some 30 messages of his. 114K were the episodes, his messages and the six readers' reports, which you read yourself; 140K were 96 steps after that, most of them small looks, commits and edits of the held list, each of which carried the whole context along (41M tokens read from the cache). So a clone takes also the notes on the held list, the commits, the looks at a run and the preparation of a page, and you keep the talk.

## 1. Where the talk stands: the layer on top of the episodes

**What he said, in his words and in order.** Read it before you say anything on this layer. You lost it three times this evening by making something new out of it.
- "Where's the layer above the episodes? Did you already create that one? Because that's what should feed the rewrite of the skills." (16:47, `03c24e58-d13b`)
- "This is now like the brief for the layer on top of episodes, because you are trying to create connections through larger stretches of time." (20:07, `65217fa7-bbff`, on what an episode is not)
- "Can we start planning the next lens on top of those accounts that we've been discussing previously?" (22:07, `f9d18394-8561`, dictation mended)
- You had described it so: it follows one subject through all the months, what we tried, what held, what came back and why, with FACTS as the example: cut six times in September, the cause found on 2 October, the big cut on 13 October, 955K on 25 December and the same kind of cause again. His answer: "Yes, about the facts, that's the correct picture. In between you are missing things like when we started to load them by openings, etc. But that was my point. So that the new lens is how we get the latest input for the final skill rewrite before next climb batch." (22:11, `fa828525-8142`)
- You offered six subjects: the record; briefs; the climb batch; how his words become rules and get lost; how you and he talk; your own context. His answer: "That's roughly right. My point is that you hold on to the organizing principle of what I told you in the last session. [...] we were talking about the cost of running and doing handovers between work stretches." (22:14, `190754e5-2006`)
- That principle, from his account of 07:30 (`a676d9ad-9fd6`, `next-steps-2026-12-31/his-account.md`): "the driving idea is to amortize the cost of searching in a huge project over the long run by leaving behind accumulated understanding from each working session." You said it back: each lesson is paid for once, and whoever comes next starts from it. "Yes, exactly, that is it. This is what we need to do." (22:17, `fc0ab488-24f0`)
- "Why are you using episodes when you are talking about the new lens? Those are not episodes. This is something built on top of them. You already had some proposed words in previous session." (22:18, `b965d4e8-8642`) Those words of yours, of 16:47 (`ff307d25-5c52`): one file for each matter that kept coming back; "what was tried, how long it held, why the trouble came back, and what was different the time that it held"; at its end "what we know now: what works, what doesn't, and what nobody has tried"; each sentence names the episodes on which it rests.
- "You summarized it well. That is the form that I want to use." (22:19, `afaebcbb-bb5f`)
- You had meanwhile cut the layer by "six handovers", a name and a number of your own. "6?!?" (22:20) and "The handover name. That's not what it is. I also still don't understand what do you mean by 6 [handovers]." (22:27, `be2dcff0-c2c9`)

**So it stands:** files by subject, FACTS first, in the form of 16:47, and his principle as the measure at each step: did the next stretch of work start from what the last one had learned, or was it paid for again? It is on file in `process-engineering/workbench/above-the-episodes/README.md`. No name, and none is to be invented. Your last message told him this at about 22:28, and he has not answered it. **Not settled, and nothing has a go:** how a file is made and checked, and when. A proposal of yours, not taken up: first the file on FACTS, he sees it, then the others; some 2M tokens for it. It needs the new episodes on facts and the record, which are the first ones to be done (section 2).

## 2. What runs: the old episodes are written anew

- **By his word** (21:44 to 22:03, on the held list): the new prompt and way of working, trialled on three accounts to which he said LGTM; joins and splits decided first by a worker per stretch, which he does not want to see; `claude -p` and not a workflow; no round of mending after it. On the price: "if that's the price for quality, c'est la vie."
- **The run:** `python3 explorations/coordinator/process-engineering/workbench/accounts/rewrite/run.py go --wide 14`, a background call since 22:05 that ends at its two-hour limit at about 00:04 UTC; the same command goes on where it stood. `run.py status` says all in two lines. At 22:29 UTC: 25 of some 218 accounts, 12.6M tokens; some 82M more, 23 points, until about 01:40 UTC. The week stood at 75 % at 22:30, so it reaches about 98 %. **Stop it (`run.py stop`) at some 96 %,** so that he and the probe session can work, and go on after the reset at 10:00 UTC on 1 January. He knows that you stop it shortly before the limit.
- **Check-ins:** 22:39 UTC, to count the cost (the first count is told him: some 25 points in all), and 00:02 UTC, to start it again.
- **Afterwards:** `run.py cites` for old names that the tree still cites; the writers' finds about later days, in each stretch's `answers.md`, into `later.yaml`; `write.md`, `check.md` and `episodes.js` brought to the new prompt. **For new stretches of the talk** the process still has to be made good enough, by trying it and mending: your proposal, not answered, is the whole first run (writer, cold reader, checker, second cold reader) with the new prompt, plus the reader who reads the days first, tried first on 25 December without any account of it.
- **His plan after the layer:** the skills rewritten from it "in principled way", the batch workflow's prompts brought in line, then the next batch from the probes.

## 3. What binds you from today, in his words, until a skill holds it

- "Thought we would first talk about this before we jump to action." (20:40) A guess of yours about a cause is talked through before anything is started on it. A plan that he lays out is said back to him, and he says when it starts.
- No new boxes and no new names. This evening you made his remark on questions the form of all episodes, then his principle a set of six. Take what he confirmed and use it as it stands.
- When he answers, look which of your messages he answers: he reads behind, and you took his answer to one message for a go on the next one.
- "The guiding principle of the rewrite is sharpening the principle, not adding if-else rules".
- Diligent cloning, as in section 0. A clone thinks what you think, so where your reading may be the fault, a fresh worker looks. An agent of the Agent tool gets his last chat messages along; a headless one does not.
- What you send him to read, read first.

For the skill writer's next task, all on the held list: loading both skills before a compaction that he asks for; an answer that stands before a Stop hook is not repeated; the agents that get his messages; four rules from the study of the unused code.

## 4. The probe session

`session_01DVPMEiwBWTwQy19cfnL7dd` writes by itself (ReadNotifications). Its word of 22:03 UTC: ready for a batch are `probe/takes` (`705681368d`), `probe/members` with two rungs (`12e7179e89`) and `probe/test-tracks` (`b359e15ccb`); `takes` and `members` conflict, solved on `probe/together-2` at `7776c298e5`. Not ready: `dispatch`, and the third rung of `members` (R-773). More: `HELD.md`, and `git show origin/probe/session:explorations/coordinator/PROBE-STATUS.md`.

## 5. What waits for him, not pressed

- After sections 1 and 2, one at a time: whether the workflows of our process move beside the coordinator skill (his order of 31 December, reflected back at about 08:30 UTC, not confirmed); `next-steps-2026-12-31/skills-settled.md`, nine places in the skills old beside new, with three questions that his words leave open; review-queue items 663 and 667 (drop `<<`, `>>` and `IntegerDomainError`?), 692, 696, 711 (what a numeral becomes, to be prepared first), 726, 727.
- The go for climb batch 47, planned from the probes, the debt map (`reviews/roots-2026-12-31/REPORT.md`) and the ledger.
- To tell him with a fitting message: the corrected numbers of the breakdown by part, and of the ledger study (`HELD.md`, 04:28 and 02:55 on 12-30).
- He posted the comment on issue 83306 of Claude Code himself.

## 6. Older, not urgent

- 17 facts from beside the batches without a clarity pass (`unpassed.py --beside`). `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. `workbench.py --named Q-N` looks for settled items in the wrong file. An effort in the `OPUS` line of the landing's and the orientation's scripts. The orientation part, 24.2K characters against his 8 to 12K.
- What parallel work costs, and why four threads run slower than one, promised on 25 December at 10:32. The three counts after the next batch (`HELD.md`). The benchmark suite, designed with him before phase 7.
- Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that."
- `clone-at-arrival.py` is on trial since 25 December, 10:03 UTC; the count is owed after about five contexts and 150 messages.

## Session

- Model Opus 5.6. The machine started at 19:54 UTC on 31 December; the process stops at about 08:50 UTC on 1 January, if nothing comes before. The week: 75 % at 22:30 UTC by our own count; it resets on 1 January at 10:00 UTC.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. GitHub: `gh api` REST only, no pull request unless he asks.
- Pages: both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL (what landed long ago counts as settled); how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public, with all session transcripts.
- What a safety check stopped is not run again, on no model. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`, `fortress-sealed` (the team's original tree, built).
