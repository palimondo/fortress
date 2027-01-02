<!-- The boot note: what is in flight, for the coordinating session after a compaction, a clear, a stop or a lost container; what waits on the curator; and what the session is to do next. Written whole by the coordinator at 07:00 UTC on 2027-01-01, for the compaction that the curator proposed at 06:58. The note before it: `git show e9ba49615d:explorations/coordinator/BOOT.md`. -->

# Boot note

**State at 07:00 UTC on 1 January 2027** (one hour later his time).

## 0. The boot: the light one, in the regime of diligent cloning

"Shall we compact and continue after light boot, in the diligent cloning regime?" (06:58 UTC, 1 January). At the last boot: "only openings of facts and positions (no full F&Ps)". And in the night: "I like you with fresh context and diligent cloning."

Both skills with the Skill tool (loaded once more just before this compaction). Then, in one go:

    cd /home/user/fortress; T=explorations/coordinator/tools
    $T/model-now.sh; tail -1 /home/user/fortress-transcripts-blinded/.backup.log; uptime -s; date -u; git log --oneline -8
    $T/positions-facts.sh --openings        # then --part 2 and --part 3, each in a call of its own; no --grounds
    python3 -c "import re
    for l in open('explorations/coordinator/POSITIONS.md'):
        m=re.match(r'^- (P-\d+) (\*\*.+?\*\*)',l)
        if m: print(m.group(1),m.group(2).strip('*'))"
    sed -n '/^- \*\*States/,/^### /p' explorations/coordinator/PLAN.md | cut -c1-600
    awk '/^## The way to the next batch/{p=1;print;next} /^## /{p=0} p' explorations/coordinator/PLAN.md | cut -c1-700
    awk '/^## /{p=0} /^## Held in chat \(2026-12-29\)/{p=1} p' explorations/coordinator/HELD.md | cut -c1-230

And `references/delegating.md`. Each fact, decision and held point is read whole before you act on it. `record.md` and `records.md` are read before the record is written or searched.

**What the last context cost:** about 200K after this same boot, 365K at the end, over a whole night with some 35 clones. What filled it were the three arcs and the final report, which you read whole, and the clones' answers. Each clone costs 0.01 to 0.05 points of the week. So go on in this way: the look, the note, the commit, the page go to a clone, and you keep the talk. A clone that runs already takes one more thing along by `SendMessage`.

## 1. Where the talk stands

**He has stopped reading the page with the arcs** (https://claude.ai/artifact/GG6AnpMPUtyZMkrFuwsNzX) at 08:06 UTC, at "Leaner briefings, out of which the facts fell" in the second arc: he could not follow it by ear, and found the opening sections an "incoherent hodge podge thrown together without any unifying thought. Writing: 2/5. Narrative: 1/5." His three comments, his question how it came about, and your diagnosis, which he has not confirmed: `HELD.md`, "Held in chat (2027-01-01)". Nothing is rebuilt before he has talked it through.

**The ask that waits for his answer** was put at 06:50 UTC: shall the five things of step 4 be built, and the full rewrite of the skills be left for later? All of it, with the evidence for each: `process-engineering/next-steps-2026-12-31/step-4-from-the-arcs.md`. In short: (1) a rewritten text is held against its full old text and against his orders, started by the writer's script; (2) what the workers are told is compared with last time before each launch; (3) each change names its rule (the reading list of each change is back in the plan already, `418429058f`); (4) the plan's reviewer checks what each change rests on; (5) after the batch each remedy whose test is due gets an answer. Three points in it need his yes: the go for some 2M tokens; only passages mended and no full rewrite before this batch, which departs from his "final skill rewrite before next climb batch"; and that he is told by name in the chat of each order of his that stays out. At his yes: point 1 first, with its trial, then 2 to 5 on a branch that goes through point 1. Not before the week's reset at 10:00 UTC.

**What he ordered for after that, in his words:** "Let's focus on what's on critical path to launching next climb batch first. Then Systematic review of this list of yours as well as what I mentioned already on my list" (01:08, `75e7710a-6bc7`). And at 00:39 (`83f5b8f4-6e93`): "Process improvement, kaizen should bring about solution to recurring problems. Where prompts alone are not sufficient we must build harnesses (workflows, hooks). And probably another level of the memory hierarchy on top of everything that gets to level of compression seen in Claude.ai memory files. That's mid term goal." Both lists, his and ours: `process-engineering/workbench/arcs/README.md`.

## 2. What the night made

- **The episodes are all written anew:** 221, in `process-engineering/workbench/accounts/`; the work after the run is done. Not answered by him: the process for new stretches of the talk (the whole first run with the new prompt, and a reader who reads the days first, tried first on 25 December).
- **The arc is a lens of the workbench,** and a live tool, not a report. That was his correction of the night: "It is about building and improving the flexible context management toolbox to answer these questions. We already have been containing reports and they ended up as dead bits". `process-engineering/workbench/arcs/`: `arc.py SUBJECT`, `--steps`, `--points`, `--of PATH` (before a text is changed: what came of its remedies), `--stale`, `--unused`; `make.py go SUBJECT` makes one (some 1.4M to 1.6M tokens).
- **Three arcs:** `facts`, his trial, with a control sample from INDEX and the reports and a final report (`arcs/facts/reports/final.md`); `worker-ground`, what reaches a worker; `rewritten-texts`, what becomes of orders when texts are written anew. He ordered the first. The other two you started on his "Continue autonomously", and told him so.
- **A blind reader of all episodes** found 54 subjects that come back; held against both lists in `arcs/evidence/subjects/`.
- **Told him, to keep:** of 15 remedies that were a rule in a text none has held for good, 8 came back, in half of these because the rule fell out of its text. `arc.py` prints 16, since two are one event.
- **What a long context does to you: the session that he asked for has reported** (07:18 UTC, `aa4bb2fe-d071`; `080b732cd0`). On a page for him: https://claude.ai/artifact/HtBEDqTwQw6qtm7cuaX6X8 ; the text: `process-engineering/long-context-2027-01-01/WALKTHROUGH.md`. Its six proposals and its one trial wait for him (`HELD.md`, "Held in chat (2027-01-01)"); none is decided. **The count of 25 December is not cited to him as a finding, and no decision rests on it.** His words: "You repeatedly keep gaslighting me about this. Worth an autonomous workbench session that does thorough analysis of my words on the subject and asks questions in my style, before you keep referring back to one single study of your you did, whose methodology I never checked."
  - **You started that count, and he did not order it** (`b0bcfd81-4b4f`). What he had asked for on 19 December was another thing: "we should do some review where I am accusing you of being in a dumb zone and then angrily compacting", based on data and over months, with what those compactions lost (`2fc9b2cc-4752`). Nobody made that review until the session of 1 January did.
  - **It was held against him again and again:** `71287615-325a`, `87343478-9e5f`, `f74e6609-ef74`, `7a944587-ccee`, `6805a8ed-0c18`, `4b6ff496-db11` and `a5d2500f-ce6d` on 24 and 25 December, `76d3f287-0ab8` on 1 January; and in an episode, where he objected on 31 December (`e4a4550f-e879`). The first of these gives an earlier study of the same evening. He did not answer the message that first gave him the count (`87343478-9e5f`).
  - **What it measured:** mistakes that somebody named. They are level from about 200K to 785K, and highest under 200K (126 turns of the older talk, 44 in 100). So "it says nothing below 250K", as you told him at 07:23 UTC (`9ca8c713-59c8`), was wrong: that holds only for the sessions of late December. The yardstick is blunt, and hardly shows even the three days on Haiku, so it does not settle his claim that the model is past its prime beyond some 200K (`2fc9b2cc-4752`); and what nobody named is not in it.

## 3. What binds you, in his words, until a skill holds it

- "Thought we would first talk about this before we jump to action." A guess of yours about a cause is talked through before anything is started on it.
- No new boxes and no new names. Take what he confirmed and use it as it stands.
- When he answers, look which of your messages he answers: he reads behind.
- "The guiding principle of the rewrite is sharpening the principle, not adding if-else rules".
- Diligent cloning, as in section 0. A clone thinks what you think, so where your reading may be the fault, a fresh worker looks. An agent of the Agent tool gets his last chat messages along; a headless one does not.
- What you send him to read, read first. A condition that he sets on a proposal is checked before you say that it is met (the two extra roots, 00:53 UTC).

For the skill writer's next task, all on the held list: loading both skills before a compaction that he asks for; an answer that stands before a Stop hook is not repeated; the agents that get his messages; four rules from the study of the unused code; the lenses of episodes and arcs and `--trail` in the skill's list.

## 4. The probes and the next batch

- **The probes have ended** (the probe session's word of 08:34 UTC on 1 January). For the batch: `probe/takes` `fc448065b9` (never `705681368d` or `1a98e82ecc`), `members`' first two rungs `75384132be` on `wip/members-two-rungs`, `probe/test-tracks` `b359e15ccb`, and `probe/together-2` `6e3a9ba056` (last code `dfaef3614f`), with which alone `dispatch` and `members`' third rung land. Every test ran once on it. None of that session's agents runs; it keeps two builds for questions. All of it: `HELD.md`, "The probes' state for the next batch's planning".
- **Functions that take any number of values** are a consolidation with a probe of its own, by his word of 07:18 UTC (`aa4bb2fe-d071`): "We'll take the variable length issue as systematic consolidation step with a specific probe in the next batch." You read that as the batch after the one being planned. The ground: `explorations/perf-probes/varargs/NOTES.md` on `probe/session`.
- **The way to the batch:** `PLAN.md`, "The way to the next batch". Steps 1 to 3 and 5, the probes, are done, 4 waits for him, 6 is the plan, and its two lists of open rows are ready in `explorations/compile-ladder/plan-47/`. By his condition, of the extra roots only "when a top-level variable gets its value" joins. The two other questions of PLAN's "What unboxed numbers have to pass" are looked up: the probes end the order of two declarations but for a rest, and not when a tuple is one value.

## 5. What waits for him, one at a time, after step 4

- **Item 703**, to be told and no question: a changed role file or prompt lands after a fresh reader, and he can take it back. **Item 727**, an ask, before the planning: what may keep a worker from mending a known gap that it has in hand. Both drafts: `process-engineering/next-steps-2026-12-31/two-asks.md`.
- **R-773:** whether the three points that he had not been told change his decision (`db0f556f-00eb`). It stands until he says otherwise.
- The three questions of the FACTS report (`HELD.md`): which start is the rule, when a full pass over FACTS runs, who decides that a fact has ended.
- Whether the workflows of our process move beside the coordinator skill (reflected back on 31 December, not confirmed); `skills-settled.md`, nine places with three questions; review-queue items 663, 667, 692, 696, 711 (to be prepared first), 726.
- To tell him with a fitting message: the corrected numbers of the breakdown by part, and of the ledger study (`HELD.md`, 04:28 and 02:55 on 12-30).

## 6. Older, not urgent

- 17 facts from beside the batches without a clarity pass (`unpassed.py --beside`). `wip/study-scripts` (`4549c7f066`) and `wip/context-trial` to `main`. The rewritten skills' test, rounds 2 and 3. `workbench.py --named Q-N` looks for settled items in the wrong file. An effort in the `OPUS` line of the landing's and the orientation's scripts. The orientation part, 24.2K characters against his 8 to 12K.
- What parallel work costs, and why four threads run slower than one, promised on 25 December at 10:32. The three counts after the next batch (`HELD.md`). The benchmark suite, designed with him before phase 7.
- Fable may judge a sharpened principle, and its words are never taken over: "That I'd allow, if its words aren't applied verbatim. But I'd need the page update to check that."
- `clone-at-arrival.py` is on trial since 25 December, 10:03 UTC; the count is owed after about five contexts and 150 messages.

## Session

- The session runs on Opus (`model-now.sh`). The process stops at about 08:50 UTC on 1 January, if nothing comes before. The week: 96 % by his page at 06:50 UTC, and it resets at 10:00 UTC; our own count runs some 5 points too high. Nothing large starts before the reset.
- **One check-in is armed:** 10:05 UTC, after the reset (`trig_01DgUUynRbug69fZQU9XjXnD`). What it asks to go on with is all done, so it only starts what has his go by then. No run of ours is under way.
- Push, in a Bash call of its own: `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`. Footer: `Co-Authored-By: Claude <noreply@anthropic.com>` and the session line, no model name. GitHub: `gh api` REST only, no pull request unless he asks.
- Pages: the arcs, https://claude.ai/artifact/GG6AnpMPUtyZMkrFuwsNzX ; what a long context does to you, https://claude.ai/artifact/HtBEDqTwQw6qtm7cuaX6X8 ; the two FACTS reports, written anew in plain words (from the talk, from our reports; the synthesis is off the page and comes anew after he has read them), https://claude.ai/artifact/NR1PKj5CmB3MTCrvEHh3Ke ; both skills old against new, https://claude.ai/artifact/RxLsTaXcB4PEvBTHFfbWrR and https://claude.ai/artifact/1aRCwcFuXZhycC4cB2F4GL (what landed long ago counts as settled); how he asks, https://claude.ai/artifact/ESHYAEYp3Zp9yQmmtHbL4m ; where agreements slip, https://claude.ai/artifact/RvjyKCciX3sGyuEKVt1s7W ; mistakes that come back, https://claude.ai/artifact/Rs555e6VKVQ5cxtWiW9inN ; skill drafts, the page for his reviews since 2 January 2027, https://claude.ai/artifact/1MgybQ8wDv7F9tpskFeFYC (made by `pages/skill-changes.py`; he has not read it yet), and the one before it, frozen in the state of before the rewrite of 25 December, to which nobody writes, https://claude.ai/artifact/9tX3rwtAgYHgbu8XZQtNhr (he has read up to change 111 there, 01:47 UTC on 2 January) ; `fortress-repo` changes, https://claude.ai/artifact/Jo2YVmkhWec3rTqnqZhB9P ; revival, https://claude.ai/artifact/8Gg1f2ZRXg462qmhcwx1T5 ; the checker, https://claude.ai/artifact/SrDZcecKRy7KbCaQiQCRUm .
- **Everything in this project is public.** It is agentic coding research done fully in public, with all session transcripts.
- What a safety check stopped is not run again, on no model. A headless session or a side worker runs no whole suite.
- Worktrees that go only at his word: `fortress-cacheprobe`, `fortress-checkerprobe`, `fortress-sizeprobe`, `fortress-wordprobe`; also left alone: `fortress-geq`, `fortress-harvest`, `fortress-sealed` (the team's original tree, built).
