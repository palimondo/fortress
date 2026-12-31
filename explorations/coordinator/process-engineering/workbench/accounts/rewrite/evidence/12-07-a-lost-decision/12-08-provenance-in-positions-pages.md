# Provenance in the curator's decisions, 2026-12-08

## The days, read before the account

All of it happened in under seven minutes, 07:59 to 08:06 UTC, in one phase of the talk (13011933-5d54.1).

**What brought it up.** Climb batch 38's third run was still being built, and the curator was going through what its earlier runs had landed. He had given a standing go for obvious errors (3259407e), and the coordinator wrote it into P-180 within a minute (5fd44d1779). It added an example of its own: "as R-1151's and R-1296's numerals did after climb batch 38b". He then asked where exactly his decisions had been changed that morning. The coordinator quoted the new sentences to him (6856fe29), and so he saw the clause.

**The complaint.** He asked: "whenever anybody would read my position again, what do you expect them to do with this sentence?" It could go to the history, but in POSITIONS it was "just wasting tokens" (13011933). The coordinator cut it (3b169b71d3, 97499b5e). He said: "check the rest of my positions for provenance like that" (74ae6846).

**The size of the check.** The coordinator launched an Opus worker, with a worktree and a branch, over all 108 decisions (f799b37f). He asked whether the clause had been in line with the skills' record sections, and why it was written so (d79d0c81). The answer was no: `record.md`, "What an entry is", already forbade it. The coordinator had been making quick edits, had tied the rule to the case in front of it, and had skipped the step that asks of each added sentence which question keeps it (aa710656). He then asked whether Opus was wasted here: the record had been consolidated under those rules, so a Sonnet scout should scan for the few instances left (f13eabd7). Opus was stopped after three minutes, with nothing changed. The scout took 36 seconds and listed 6 clear clauses and 11 unsure ones. The coordinator made the cuts itself, in eleven entries (4df930d355, 5e212281).

**The turn.** While the cuts were being applied he wrote: "But some provenance is warranted. Is this only in the history? What do the instructions tell you? I don't want to reinvent a new process or contradict myself." (fede24b5). Only then did the coordinator look up the rules on marking whose decision a clause is. It found that it had cut two clauses wrongly, and restored them (686063c379, 211f2fc0):

- P-182: "the coordinator's proposal, to which the curator answered 'OK'". This mark had been put in on purpose the day before (eb40d3bf3d).
- P-98: "The curator took it on the coordinator's recommendation." The sentence after it, "It stands and blocks no work", is status and stayed out.

The ground is the hook `curator-words-reminder.sh`, made after the coordinator had once recorded its own proposal as his decision (November, climb batch 29's numerals): a short assent accepts the gist, not each clause, and what he did not take up in his own words is marked as the coordinator's. `record.md` says only that the few words that say whose decision a choice is are not status.

**Why the two were cut.** The briefs of both workers named "on whose recommendation" as provenance to be cut, and the coordinator had itself named P-98 and P-182 beforehand as cases to find (3208d2ce). So the scout listed them among the clear cases. The mistake was in the question, not in the scan.

**What was kept from the start.** P-46 (the rule is in the review's words, not his), P-175 (the past-tense account is the reason), P-79 (the past change is an example of the rule), P-169 and P-170 (pointers to where the design is described).

**What came of it.** Nine entries besides P-180 are shorter, and their old text is in the history. He did not answer the last message; his next one, at 08:15, is on another matter. No skill was changed. The line between the provenance that goes and the mark that stays was drawn only in this talk and in the history note of the two entries. At 11:04 the landing workflow edited P-182 again and kept the mark on purpose (7b82691436). Both marks still stand on 31 December.

**For whoever does this again.** Ask of each clause what a reader would do with it. When, in which batch, his earlier leanings and the story go to the history. Whose wording it is stays, because it tells a reader how far the text binds. Read the rule before writing the brief, and send a scout where an earlier pass has already cleaned.

## The account, held against the days

The account is one file, `12-08-provenance-in-positions.yaml`, and covers the whole matter. Its course of events, its times, its commits and its worker numbers are right. The points below are in order of weight.

**1. It gives the faulty brief as the method, and tells of the fault only later (reader who was not there).** `method` describes the scout's brief as the way that worked, with "on whose recommendation" among the things to find. Only the last paragraph of `done` says that these very words caused the two wrong cuts. Somebody who takes the brief from `method` repeats the mistake. Nowhere does the account say how the brief should have read: leave "on whose recommendation" out, and name the mark of a proposal among the things that are no provenance.

**2. The rule that the episode turned up is buried, and has no source and no reason (reader who was not there).** The rule is the most useful thing here: how a decision came about goes to the history, and the words that say whose wording it is stay. The account has it in the middle of `done`, as what "the instructions" say. It does not name them. They are the hook `.claude/hooks/curator-words-reminder.sh`, which says that a short assent accepts the gist and that a proposal is marked, and `record.md`, "What an entry is", which says that the words on whose decision a choice is are not status (211f2fc0). It also gives no reason: the mark tells a reader how far the wording binds. The hook was made because the coordinator had once written its own proposal down as the curator's decision (its header, climb batch 29's numerals). Without the reason the mark looks like the same waste as the clause in P-180.

**3. It names no entry (both readers).** P-180, P-98 and P-182 do not occur, nor do the five that were kept. P-180 is where the curator found the clause, and somebody who was there would look for these numbers. The five kept cases, each with its reason in 5e212281, are the best examples of what is not provenance: P-46 says that the rule is in the review's words, P-175's past-tense account is the reason, P-79's past change is an example, P-169 and P-170 point to the design. The account says only "kept 5".

**4. The Opus worker was not set to rewrite 108 entries (both readers).** The title says "in place of a rewriting of all 108", and `first_try` says "to rewrite all 108 entries". The brief was to go through all of them, to cut only the provenance clauses, and explicitly not to reword what stays (brief of a63ece4eaba658b77). So the two tries had the same task, and differed in the model, in the worktree and branch, and in who made the cuts. The lesson is about the size of a check, and the account makes the first try look more foolish than it was.

**5. The curator's worry is cut short (reader who was there).** The account has "whether some provenance is not warranted, and what the instructions say". It leaves out "I don't want to reinvent a new process or contradict myself" (fede24b5), which is why the answer had to come from the written rules. He also wrote this while the cuts were being applied, before he had seen them. "Asked at once" reads as a reaction to the result.

**6. Two smaller errors.**
- "A decision that the coordinator had written down that morning": P-180 is of 23 November (e42459528e). Only one sentence was added that morning (5fd44d1779), on the curator's standing go for obvious errors. An addition to an old entry is just where such a clause slips in.
- "Consolidated under these rules only days before": he said "when we last consolidated the record" and gave no time. The consolidation of 4 December was of FACTS. The last passes over the whole of POSITIONS that I find in its commits are of 21 and 22 October.

**7. It does not say how the matter stood at the end.** No skill was changed. The rule that a proposal is marked stayed in a hook, which the coordinator's own session gets after a write and which skips workers, so no scout or worker sees it. The curator did not answer the last message. The landing workflow kept P-182's mark on purpose three hours later (7b82691436), and both marks still stand on 31 December.

**What it has better than my page.** It counts the doubtful cases rightly: the scout's report names 10 entries, and both the coordinator's message and my page say 11. It gives the sums cleanly, 6 and 5 cut, 5 kept, ten entries shorter for good. It says what the scout was told in enough detail to use again, apart from the fault in point 1. It sees, as I did, that the brief and the coordinator's own forecast caused the two wrong cuts.

**What is not of this matter.** Nothing.

## Verdict

**Would somebody who was there find the days again?** Yes. The clause, the question, the stopped worker, the scan and the two clauses put back are all there in the right order. They would miss the entries' numbers and the reason why the curator asked for the instructions.

**What would somebody with the like work do differently because of it?** They would send a small scout that only lists, and make the cuts themselves. If they read to the end of `done`, they would also keep the words that say whose proposal a wording is. If they read only `method`, they would write the same faulty brief. They would not learn where the rule stands, or that no worker is shown it.

**Grade: 3.**

**What in its build brought this about.** The fields part the story into `method`, `done` and `worked`, so the method stands as sound in one field and its fault stands in the next, with no field for what to do next time. The title and `worked` tell of the count of cuts, so the account seems to be about saving tokens and a cheaper worker. Its centre is the line between provenance and the mark of whose words an entry holds. The numbers of entries seem to have been left out so that the text reads plainly; a number with a few words would do both.
