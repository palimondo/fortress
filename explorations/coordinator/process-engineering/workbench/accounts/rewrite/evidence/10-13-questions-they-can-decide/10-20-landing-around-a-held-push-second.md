# The landing of climb batch 20, 2026-10-20

## The days, written before the account was opened

**What brought it up.** Climb batch 20 was launched at about 07:07 UTC on a standing go, with two rungs: I (the integer power) and A (the array sites). Its record said that nobody else writes in the main tree or pushes `main` "while the run gathers and commits" (`CLIMB-BATCH-20.md`, section 5, step 5), and the boot note said the same. The review before the launch had found a third team demo that rung I would rewrite, `npbft.fss:130`. The curator had said of the demos "Let's not touch them". The coordinator launched with the rewrite as the default and asked him only at 07:23 (6ce5ba62-0b06; later texts say "about 07:40").

**The slip.** The coordinator armed its check-ins one at a time. Each one wrote the next trigger's ID into the tracked boot note, committed it and pushed it. The first, at 07:54, did no harm. By the second, at 08:41 (e423ad22-e5fc), the gather was at work in the same checkout: it had committed rung I (`5ad4a9957`, 08:38) and had rung A's patch staged by `git apply --3way --index`. The coordinator ran `git add explorations/coordinator/BOOT.md && git commit -m ...`, without paths on the commit, and pushed to `main` and two copy branches. So `e487cec2d`, "Boot note: the next check-in", holds rung A's whole library change and tests. Both rungs stood on `origin/main` for about half an hour before the gate ended. The gather noticed, did not force-push, and put rung A's message and record into `444f37018`. The gate then passed on the same code: distance 31 to 5, count 28 to 3.

**The held push.** The batch's review held the push on two points that only the curator could lift: the third demo, and the early push, which could not be undone. The run ended at 09:17. At 09:19 the coordinator put both to him (d561c919-fb12), owned the slip, recommended keeping the history, and sent a push notification. Then nothing ran until 11:52. Its boot note had put the landing steps after the push.

**His answers,** 11:52 (4f8c05e6-ae76): keep the rewrite, and from now on keep all demos running (P-79); keep the history, "no problem"; but commit only files named explicitly, never `-a` or a dot. A minute later he asked whether the steps after the landing had run, since "we still need to review what landed" (2ae9cab6-cf1a). The coordinator pushed at about 11:55, swept the task list, and started the review and the skill writer. It told him that it had named the file in `git add`, and that the plain `git commit` took the rest of the index, so the paths belong on the commit itself (c2835993-fe75). Its answer on the steps, "They're running. Only the push waited for your answers" (edae0677-2587), hid that they had only just been started. He had seen nothing running and had received no notification, and asked why they had not run at the landing (205cf687-b552). Then it said plainly that his answers blocked only the push, and that waiting with the rest had lost 2 h 40 min (a915ef3c-73d5).

**What came of it.**
- In the coordinator skill (`1130effc7`, after a cold read `222c9d5fe`): commit with `git commit -- <paths>`; edit no tracked file in the main tree from the launch to the run's end, the boot note included, and push nothing to `main`; keep run and check-in IDs in a scratchpad file; sweep the task list as the landing's first step; when a push is held, take the other landing steps at once on the local commits.
- The landing review (`5c4662bfb`, section 6; reported in 2b0509c7-475a) found that two of these rules were not new. `fortress-repo`'s `committing.md` already gave the command with paths, and two skill texts already said to arm all check-ins in one turn and not to chain them. The chain is why a check-in touched the boot note at all. It also found the other half of the fault open: the gather leaves a patch staged between two commands (finding 14, filed in PLAN by `bd33a2f8b`). The coordinator's message to the curator named neither.
- The routing was done at 13:03. The curator's hold on all batches that evening (b178bc78-0cf3) had another cause.
- Later the closed time was narrowed: on 2026-11-07 to the stretch from the gather's start to the batch's push (817a74f2-cc3e), which is how `batch.md` has it today. A note of 2026-12-28 in `sources.md` says that no push is held any more.

**What I would tell a successor.** A shared checkout has one index, so put the paths on the commit, not only on the add. Ask about a change that goes against the curator's word before the launch. When something waits for the curator, ask which steps truly depend on the answer and run all others. And when asked whether something ran, say when it was started.

## The account, held against the days

Only one account was named for this episode, `10-20-landing-around-a-held-push.yaml`. I checked its course, cause and outcome against the talk, the commits, the skill texts as they stood before and after, and the landing review. I found no false statement in it.

**1. It does not say that its second and third rules were later cut back (lacking, the weightiest).** The outcome says that the coordinator edits nothing tracked in the main checkout "from the launch until the run ends", and that with a held push only the push waits. Both are true of 20 October. But the first was narrowed on 2026-11-07 (817a74f2-cc3e). On 2026-12-28 the curator ordered the coordinator to undo its "wrong interpretation": the main tree is closed for the gather alone, no push is held any more, and the merged code goes to GitHub before the gate on purpose (`.claude/skills/coordinator/references/sources.md`, the entries of 2026-12-28; `references/batch.md`, "While it runs"). So what this account treats as half of the harm, code on GitHub before the gate, is normal today. Somebody who was not there could close the tree for a whole run because of this account, or hold a push, which the curator has since rejected. One sentence at the end of the outcome would prevent it. This lies after the episode's day, but without it the account misleads its second reader.

**2. It does not separate the two faults of 08:41 (lacking).** The commit without paths took rung A along. The push was a fault of its own: rung I was already committed on `main` at 08:38, so the push would have sent it out before the gate even if the commit had named its path. The account gives both facts and does not draw this. A reader can take away that `git commit -- <paths>` would have been enough. My page does not say it either.

**3. The last paragraph of the outcome is another matter (too much).** The `immutableArray` forms have nothing to do with the main checkout or the held push. They have their own talk (27394624-19e6, 267e9424-7be1, 70e2f6ac-6328) and their own probe report. Here they end the story on a side track, and the reader who was there would look for them elsewhere.

**4. It names no entry of the record (small).** The answer on the demos became P-79, and the decision that let the batch rewrite two demos is P-153. Somebody who was there knows both by these names, and somebody who was not could look up with them what holds now.

**5. It does not say whether the rules worked (small).** In the next batch, on 2026-10-23, the log of `main` shows only the batch's own commits from the gather's first commit to the last one of the commit stage (16:45 to 17:55 UTC). That is a first sign that keeping the check-in's IDs out of the tracked boot note removed the cause.

**What it has better than my page.**
- It explains the gather, the gate and the check-ins before it uses them, so that a stranger can follow.
- It notes that the check-in asked only whether agents were alive and not which stage ran, and that `git commit -q` hid the list of files. Both are true (the command of 08:41) and useful, and I had neither.
- It is fairer on the answer edae0677-2587. I wrote that this answer "hid" that the steps had only just been started. In fact it gave their start, "at about 11:55 UTC". What it left out was the lost time, as the account says. My sentence is too strong.
- It says that the skill already had a general sentence, to start at once whatever may start, and why that did not help: the list of landing steps was silent on a held push. The sentence stood in `SKILL.md` before the change.
- It reports the cold reader's finding that `git commit -- <path>` refuses a new file.

Where both agree, they agree on the main point: the rules on named paths, on keeping `main` free and on arming check-ins in one turn existed already and were not followed.

## At the end

**Would somebody who was there find the days again in it?** Yes. The order, the reasons, the two points that held the push, the curator's rule and the curator's question about the lost time are all there and right. Only the record's names for the two decisions are missing.

**What would somebody with the like work before them do differently because of it?** They would put the paths on the commit itself, keep a routine check-in from writing into a shared checkout, look at which stage runs before they touch it, and sort the steps by what truly waits for an answer. Without the addition in point 1 they might also close the main tree too long or hold a push, against today's rules.

**Grade: 4.** It is correct, clear and useful. It needs one sentence on what became of the rules, one on the push as a fault of its own, and the last paragraph of the outcome taken out.

**What in its build brought the shortfall about.** The outcome is told as of the evening of the day, and no part of the form asks what became of a rule later, so a rule that was since withdrawn reads like one that holds. The `immutableArray` paragraph seems to have come in because it stands in the same message as the report on the landing (2b0509c7-475a), which the outcome follows line by line.
