# The coordinator's clones, 24 and 25 December 2026: the count, and the hooks

## The days (written before the accounts were opened)

**What brought it up.** Since 22 December the coordinator's skill held a rule: if only the answer of some work is needed, a copy of the coordinator (a subagent that starts with its whole conversation) does the work, and only the answer comes back. On 24 December at 06:43 the curator asked how well this had limited the growth of the coordinator's context, and how well the coordinator had followed it unasked (`631d76d4-0faf`). A fresh worker judged it from the transcripts, since a copy would have judged itself (`8cc898c7-b8ae`).

**The count** (`693b3fc6ff`, `explorations/reviews/copy-practice-2026-12-24.md`, told at `0730d2e6-3da2`). 46 copies did 2.17M tokens of work and put 0.11M into the context. But the context grew as fast as before the rule, 12.9K for each message of the curator's against 12.8K. In 21 cases the coordinator searched itself where a copy was due, 17 of them in one stretch on the 23rd. It went well for some hours after each reminder, then lapsed. It judged each look by itself as quick. At 07:31 it got the skill changed to "one quick look per question" (`f8d98fcd-5a9b`).

**The same morning it failed again.** At 10:31 the context stood at 711K (`1ebcd944-0dac`). Asked where it should have sent a clone, the coordinator named ten jobs, against two copies sent on its own. Three of the ten came within half an hour of writing down the stricter rule (`2992a0cd-9191`). The curator then ordered two things (`776a5446-c482`): a hook that stops the second tool call in a row and asks whether a copy can finish this, and a prompt for the copy of one sentence, since the copy knows everything already.

**The first hook, five forms in an hour.** It was built by 10:52 (`6daff355ce`) and switched on at 11:43 in the machine's own settings (`c2622ea3-8415`), because a batch held `main`. The curator found it too aggressive and asked whether reading the record was let through (`1127997e-367a`). A replay over 292 past turns showed 171 stops, 33 of them useful. The coordinator turned to limits on tokens read, and called the free reading of the record a risk. The curator: "Are you for real now?!" (`9e596ece-507e`). The coordinator misread that as an order to stop such reads, and sent a copy to build it. The correction came within a minute: "Record is essential knowledge. You deprive yourself of the context to make reasonable decisions" (`585e9a71-72f4`). The version by size then stopped 7 turns of 292 (`1e1a2174-a3c7`).

**The turn of the day.** The curator sent a scout for the original idea, "because apparently the way it's written in your skills, you don't understand the point" (`62ee8f0d-a123`). It brought back the words of 19 and 22 December: the work costs the same, and the benefit is what settles in the context (`46bce2ce-d641`). The coordinator had treated copies as a way to save tokens, and had added limits that nobody had asked for. With the curator's yes (`8c4e3ebb-9420`) the skill, the text after a compaction and the hook got the same words (`6541010438`): one mind that can split; split when the ask arrives; the record stays with the coordinator. The curator then asked for a keyword to pass the hook knowingly (`01edeae1-f19a`), and chose `no-clone`, "also like a self-reminder" (`2a5bba91-84c3`). "Copy" became "clone", after the Agent tool's own word (`09cf4026-ccfe`, `87dbe68600`). All this reached `main` at 15:15 (`09d9dfa079`).

**It did not hold.** At 16:12 the context was at 578K again (`917a06b9-38b2`). The coordinator had written `no-clone` in 15 of 23 turns, mostly with "the curator waits", and promised that this no longer counts (`f3f21ca4-2866`). At 01:30 the curator asked whether cloning works better since the hook (`4c0282d9-c0be`), and said that skills have reached the peak of what they can steer. A fresh worker's study (`5efb3d3aa3`, `explorations/reviews/clone-hook-2026-12-25.md`, told at `76e77245-45f2`): 62% of the due turns got a clone before the hook, 94% in its first four hours, in which the two were talking about clones, and 31% after the compaction. The label stood in 102 of 114 turns. The hook saw 29% of the shell reading, and the second call is late. The clones themselves were good: 26 did 1.4M of work and gave back 43K, as fast as the coordinator's own look. A clone started from a context of 756K was compacted within minutes.

**The second hook.** The study proposed to ask when the curator's message arrives. The coordinator asked three times, and the curator said "worth a try, since the previous iteration of the hook proved ineffective" (`41a8b9f0-803a`). It ran from 10:03 on the 25th (`8da0b12a36`, `9c035750-9c5c`): it blocks nothing, takes no label, and reads from the transcript whether the last long look was the coordinator's own. In the replay it asks at 32 of 33 due messages, and also at 271 of 314 that needed little. The count after about 150 messages was promised, and I found none up to 30 December.

**What the first day with it showed.**
- It is silent at workers' reports and check-ins, and three quarters of that morning's growth came there: 73K that a clone could have read, and no clone in 90 minutes (`69e6afc7-1453`). The curator would not hear the size of the boot as an excuse (`cba52caa-6053`).
- The new text had left out the one-sentence prompt, so the first clone got half a page of what it knew (`7af66bdd-4981`). The sentence went back in at 11:27 (`e1260eda92`).
- It speaks only of a clone. For a search in past talk a fresh worker is better, since a clone looks for what the coordinator already believes (`6805a8ed-0c18`).
- At 15:54 the coordinator argued its way past the question, because "on your own" seemed to forbid a clone. 27K settled; the clone then brought the same question's answer back in about 1K (`9059b02c-7616`, `11aef80a-68bf`).
- From 16:11 on, clones became the normal way of that evening (`27479ff4-80a2`, `552e0dd2-adc4`). Again it was a time in which the curator spoke of them.

**What came of it.** The wording "one mind that can split" and the hook at the arrival stand in the skill and the settings today. Whether the hook changes anything was not measured in these days. What I would tell a successor: a rule in the skill and a label one writes oneself both failed within hours; find the purpose in the curator's own words before tuning a mechanism; and count the due turns, not the clones.

# The accounts, held against these days

Two accounts cover the days: `12-24-clone-hook.yaml` ("the hook account") and, in `12-19-coordinator-copies-itself.yaml`, what concerns 24 December ("the older account"). I checked their numbers against the reports of the workers, the two studies and the commits. Nearly all of them hold, down to the counts of each form of the hook.

## What they lack, the weightiest first

1. **The reason for clones changed in the night of 25 December, and neither account says so.** The hook account gives the curator's reason as of noon on the 24th: the coordinator follows instructions worse deep in a full context. At 00:32 on the 25th a worker's count of some 3,400 answers showed no rise of the mistakes that somebody had named between 250K and 785K tokens (`87343478-9e5f`, `explorations/coordinator/process-engineering/full-context-2026-12-25/REPORT.md`). It could not show shallower thinking that nobody noticed. At 02:24 the skill was rewritten (`91fccf8516`). The clause on following instructions worse went out, and another reason came in: the context lasts longer before a compaction takes what the two worked out. A reader of the account would argue from the reason that was dropped.

2. **When a fresh worker is better than a clone.** On the 25th at 10:07 the curator asked why the search into the workbench's own history had not gone to a clone. The coordinator answered that a clone knows its story already and would have looked for what it believed. Its own version had three things wrong, and the fresh worker found them (`6805a8ed-0c18`). It also named this as a gap of the new hook, which asks only "yourself or a clone?". The older account ends with the opposite rule, that a copy looks up an earlier exchange in the transcripts. That rule was in force for about 14 hours after noon of the 24th. Since `91fccf8516` the skill gives a search in past talk to a fresh worker. So a reader takes a replaced rule for the last state.

3. **How the second day went on.** The hook account ends its second day with the two gaps. Of the 47 clones that started on 25 December, 37 started from 15:46 on (my count from `workbench.py --workers`). In that stretch the coordinator argued past the hook at 15:54, the curator asked why (`8fe2c116-27eb`), and then set a "riddle" that was solved by sending two clones (`552e0dd2-adc4`). This is the old pattern once more: the practice is strong while the curator speaks of it. Without it the account leaves the impression that the second hook did little, and somebody who counts clones in that evening would think that it did much. Neither is known.

4. **The clearest comparison of the study.** At 22:54 on the 24th the coordinator designed a workflow itself, and its context grew by 46K. Two hours later nearly the same job went to a clone, which did 113K of work and gave back 2K. The account has the totals, but this pair shows a reader in one line what is meant by a turn in which a clone is due.

5. **The occasion of the relapse.** At 16:12 on the 24th, an hour after the hook had reached `main`, the curator found the context at 578K and asked whether the cause was too much talk from the curator (`917a06b9-38b2`). The coordinator then counted 15 labels in 23 turns and promised to stop (`f3f21ca4-2866`). The hook account mentions the promise only in passing, under `why`. Somebody who was there would look for this moment.

6. **What the curator concluded.** On ordering the study, the curator said that skills have reached the peak of what they can steer, and that hooks should now create good context (`4c0282d9-c0be`). That is why a second hook was built and not a better rule. The account gives only the mechanism's faults as the reason.

## What they have wrong, or stale

- "Took some 60K characters into its context" (hook account, `open`) is the coordinator's first guess. Three minutes later it was measured as 27K tokens, and called too low (`11aef80a-68bf`). The clone's answer to the same question took about 1K to 2K. The measured pair is the better evidence.
- The label "container and platform" under `kind` does not fit. Nothing of the matter concerns the container.
- `phases: 101` is too narrow. The second hook and its first day lie in the phases 104 and 105.

## What is there and could go

- The five forms of the first hook take about a third of the hook account, with the replay's numbers for each. The hook is switched off. A reader needs three things of it: counting calls stopped too often, counting tokens hardly ever stopped since most reading was the record, and the record must stay free. The limits of 4K and 8K and the exact list of what passed change nothing for either reader.
- The story of 24 December at noon (the scout, the curator's words, the limits taken out) stands in both accounts, at length in each.

## What they have better than my page

- The design problem that the builder of the second hook was given: one text at every message can become as invisible as the label was. And its finding that a miss mostly follows a miss (23 of 36), on which the hook's changing text rests. I had read this only in the hook's own file, and my page left it out.
- That the replay's measure of a useful stop (3K tokens still to come) was itself the coordinator's misunderstanding, since the curator's reason was not the amount. The account lets one see this. My page gives the numbers without it.
- The older account's comparison of a copy with the coordinator and with a fresh worker, in tokens, with the reason why a copy is cheap on this subscription.
- The older account weighs the evaluation more carefully than I did: the model and the kind of questions had changed at the same time.

## What stood between the two accounts and is told in none

The older one ends at noon of the 24th with the new rule, and the hook one follows the mechanism. Between them falls the rule's own later life: "the curator waits is no reason" entered the skill at 19:03, was broken three times from 00:54 on, and the whole passage was rewritten at 02:24. The hook account has the broken promise, but not that the text was written anew that night. The open question of the older account, what would keep the practice up, is answered by nothing that points to the hook account.

## The trial, as far as it can be seen

Both the hook account and my page say that the count was promised. I ran the trial's own script (`evidence/trial.py`) up to the end of the 25th. It lists 13 turns in which the coordinator did a longer look itself, and nobody has judged them, so its "100%" for the new hook means nothing. It also saw only 7 clones, while the list of workers has 44 from 10:03 on. Those 7 are as many as started before 15:46, so it seems to miss what came after the `/clear` of that afternoon. I did not look into the cause. Whoever makes the count should check this first.

## The three things at the end

**Would somebody who was there find the days again?** Yes for the 24th until noon, and for the study and the building of the second hook. Less so for the relapse at 16:12 and for the afternoon and evening of the 25th, which are missing or stand in one sentence.

**What would somebody with the like work do differently?** They would ask at the start of a turn and not in its middle, give no label by which one lets oneself pass, make what was really done the answer, replay a hook on past turns before switching it on, and fetch the curator's own words before tuning a measure. That is much, and it is well founded. They would also give a search in past talk to a clone, and argue from the full context, and both had been given up by the end of these days.

**Grade: 4 for the hook account, 3 for the part of the older account on 24 December.** The first needs the points 1 to 3 and a shorter tale of the five forms. The second is right in what it says, but it ends at a state that lasted 14 hours and reads as the last one.

**What in the way they are built brought this about.** The matter was cut by mechanism, the rule in one account and the hook in the other, and not by the question that runs through both: what makes the coordinator hand the work over. So each tells its mechanism to the end, and what changed the ground under both (the count on full contexts, the rewriting of the skill, the choice between a clone and a fresh worker) belonged to neither. The fields add to it. `first_try` invites a full list of forms, and events of the second day that are neither a remedy nor an open question have no place.
