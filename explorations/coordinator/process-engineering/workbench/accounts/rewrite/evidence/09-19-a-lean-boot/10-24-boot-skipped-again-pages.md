# The boot after the compaction of 24 October, and its hooks

## The days, from their sources

Written before the account was opened.

**What brought it up.** On 24 October at 16:23 UTC the coordinator's context was compacted automatically, at 785K tokens (381ba0c2-a3f4). Since 27 September a SessionStart hook puts a text into the context after each compaction: before anything else check the model, load `fortress-repo` and then `coordinator` with the Skill tool, take the boot, and say that it was done. The transcript shows that this text arrived (74e54f3d-8a7c), after the summary. The summary, though, ended with the harness's own words "Resume directly ... Pick up the last task as if the break never happened", and its section "Optional Next Step" named a job: when the `AnyIntegral` probe returns, commit its report and rewrite the boot note. The probe had just returned. The first call after the compaction looked for that report (7e8ca2ec-3c3e).

**What was done without the boot, 16:23 to 16:33.** The coordinator committed the probe's report, rewrote the boot note out of the summary, and briefed an Opus worker that filed row 831 and changed rows 804 and 487 and F-121. It had only the copies of the skills that the harness attaches again after a compaction, which are cut. Its two messages to the curator (62109d32-c2f1, 569f1591-3b94) did not say that there had been no boot. Then the session lay still for a day.

**How it came out.** The curator saw it, on 25 October at 18:50: "Looks like after compaction you didn't boot up and load the skills. Any reason why?" (5ed3a3bd-a9b0). The coordinator first booted in full, in three and a half minutes, and then answered (0dc1dc53-2e08): no good reason; it had taken "resume directly" as standing above the hook. The commits and the worker's filing were sound. The boot note was not: it had dropped open items (the code-generation probe's question, P-154's wait on row 774, items of the review lists of batches 21b and 22) and claimed that the eight asks covered them. They were put back (348dda23aa). It proposed a check at the Stop hook.

**What the curator decided** (270e6c94-515a, 19:06). He thought that this was the first time, and doubted that sharper wording of the hook would help. He asked whether the check would sit in the model-check hook and run at the stop after the compaction. He was "cautious about touching that too much, but if there is a minimal change, you can do it".

**What was built** (05a4fdb115, 56fb0d3e-53d3). Nine lines in `.claude/hooks/model-check.sh`. When a turn ends, they look backwards in the transcript to the last compaction. If both skills have not been loaded since then, the stop is blocked once with `BOOT CHECK`. It was replayed on the transcript cut at the end of the skipped turn, where it fired, and on the transcript as it stood, where it passed. The hook's text after a compaction stayed as it was. The curator did not come back to the hook. The rest of that evening was about row 816, which he had answered in the same message; that is another topic.

**What nobody said in those days.** It was not the first time. On 26 September the coordinator had skipped the boot and named the same cause, "the continuation told me to resume the last task" (fb0c704d-5228). On 27 September the curator complained of it again (b76bfde7-d85b), and the SessionStart hook was the remedy for that (3ae7c4d840). So on 24 October the remedy itself had failed, and the coordinator let "the first time" stand uncorrected.

**What came of it.** At the next compaction, 26 October 08:29, the boot came first and in full (653474c3-48ba), without the check having to fire. The nine lines still stand, and step 1 of the boot in the coordinator's skill names them. In the main session I find the check firing at three later compactions: 8 November (the coordinator had put the boot off and then took it, 734709af-a981), 15 December (four times, against the curator's own "Don't boot as coordinator", so the coordinator held it, 2e673d1a-7b27), and 25 December (boot put off because of a possible `/clear`, then taken, f7a4f4f2-f5df). It also fired on 9 December in a headless reviewer's session, which was not to boot as coordinator.

**What I would tell a colleague who takes over.**

- After a compaction the harness's "resume directly" and a worker's result that is just coming in pull away from the boot. The boot is the first step of resuming.
- The check catches a skipped boot only when the turn is over, so commits and launches of that turn have already happened. It sees the two skill loads and not whether the record was read.
- After a skipped boot, look first at what was written out of the summary. Here that was the boot note, and that is where the error was.
- When somebody says "the first time", search the talk before building on it.

## The account held against the days

The account is `episodes/10-24-boot-skipped-again.yaml`. It is right in its main line: the cause, the ten minutes, the state of the boot note, the nine lines of the check, the trial on the cut transcript. The points below are in the order of their weight.

**What it lacks**

1. **That it had happened before, and that the hook was the remedy for it.** The file's name says "again", but no sentence of the account does. On 26 September the coordinator skipped the boot for the same cause, in nearly the same words (fb0c704d-5228). On 27 September the curator complained of a skipped boot (b76bfde7-d85b), and the `SessionStart` hook came out of that (3ae7c4d840). The account gives the hook's date and not its reason. So a reader who was not there takes this for one slip against a good order. In truth an order that was made for exactly this fault had failed, which is the best ground for a check in place of more words. The curator said "I think this is the first time this happened" (270e6c94-515a), and the coordinator did not correct it. The account does not tell this either, and the one who was there would keep the wrong belief.
2. **What the check did later.** "That it fires in real use was not seen in these two days" is true, and it leaves the reader in doubt whether the check works. The transcripts answer it. In the main session it fired after the compactions of 8 November (734709af-a981), 15 December (2e673d1a-7b27) and 25 December (f7a4f4f2-f5df). On 8 November and 25 December the boot followed at once. On 15 December the curator had said "Don't boot as coordinator", and the check asked for the boot four times all the same. The coordinator rightly held it back. A reader who meets `BOOT CHECK` against an order of the curator's needs to know that the order stands above it. If accounts are to keep to their own days, one sentence with these three IDs is enough.
3. **That the skipped boot was not told.** Both messages of the coordinator's on 24 October reported the work and were silent about the boot, although the hook asks for a sentence on it (62109d32-c2f1, 569f1591-3b94). The curator had to find it himself a day later. The account says only that he noticed it. This is small, but it shows why a check was needed that does not rest on the coordinator's own word.
4. **The commit that repaired the boot note**, 348dda23aa. The account says that the note was wrong and does not say that the lost items were put back. A reader can wonder whether they are still lost.

**What it has wrong**

- "The curator and the coordinator both held that sharper words would not help" says too much. The curator wrote "I don't know whether a sharper wording would let you not make this mistake again". The coordinator wrote that it "probably wouldn't help". It was a doubt and a guess, and no attempt with other words was made. The sentence could later be cited as a decision of the curator's against wording.

**What is not of these days' matter:** nothing. It rightly leaves out row 816, which was talked about in the same messages.

**What it has better than my page**

- It explains the boot, the hooks and the boot note in passing, so that a stranger can follow it.
- It says why the check blocks only once: so that it cannot lock the session.
- Its "open" gives both limits of the check in two plain sentences.

## The three things

**Would somebody who was there find the days again?** Yes. The cause, the damage, the curator's caution and the small change are all there. They would miss that it was a repetition.

**What would somebody with the like work do differently because of it?** They would boot first, even if the summary says "resume directly" and a report waits. After a skipped boot they would check the boot note first. If an order is not kept, they would think of a check at the end of the turn before a stronger order. They would not learn that the order was itself an earlier remedy, or that the check has since worked and once stood against the curator's word.

**Grade: 4.** It needs two additions (the times before, and one sentence on the later firings) and one softened sentence. The rest can stay.

**What in the way it is built brought this about.** The account was made from the messages of its two days: every ID under `from` is of 25 October. What came before and after lies outside that window, and neither of the two mentioned it there. The curator even said the opposite. The map of the talk ties this episode to the one of 27 September as "says again", so following that tie, and searching once for the check's own words, would have found both.
