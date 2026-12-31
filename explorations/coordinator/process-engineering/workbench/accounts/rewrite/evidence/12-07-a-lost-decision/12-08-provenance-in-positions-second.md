# 8 December 2026: provenance in the entries of POSITIONS

## The days, before the account was opened

All of it lies in half an hour of one morning, 07:49 to 08:28 UTC, while the third run of climb batch 38c was working on the main tree and its gather was near.

**What brought it up.** At 07:49 the curator gave a standing go: an obvious error that a landing's review finds goes into the next batch without a go of its own (3259407e-b79d). The coordinator wrote this into P-180 within half a minute (`5fd44d1779`) and tied to it the case at hand: "as R-1151's and R-1296's numerals did after climb batch 38b". He saw the sentence only because he asked, on another matter, which entry had been changed (794af5d7-4a22), and the coordinator then quoted all three of the morning's changes to his decisions (6856fe29-0faf). He answered at 07:59 (13011933-5d54): this is precise provenance beside a forward-looking statement, but "whenever anybody would read my position again, what do you expect them to do with this sentence?" It can go into the history; in POSITIONS it wastes tokens. The clause was cut within ten seconds of work (97499b5e-b4a4, `3b169b71d3`).

**The search through the rest.** "check the rest of my positions for provenance like that" (74ae6846-8b58). The coordinator launched an Opus worker at xhigh effort that was to go through all 108 decisions, rewrite them on a branch and report (f799b37f-997d). He asked whether the clause was in line with the skills, and why it was written so (d79d0c81-26f9). The coordinator said no: `record.md`, loaded at boot, already says that an entry states the present and that a batch or a date is history. It had tied the rule to the case in front of it in a quick run of edits, and had skipped the step that asks of each added sentence which question keeps it (aa710656-1981). So the rule was there and was not applied; no new rule was needed.

He then questioned the size of the work: the last consolidation had already run under these rules, with cold reads, so a Sonnet scout that only looks for such places would have been enough (f13eabd7-f5f0). The Opus worker was stopped after three minutes and 20 calls, with nothing changed. The scout read the file in 36 seconds and listed 6 clear clauses and 10 entries with an unsure one (3208d2ce-5b9f; scout a23ec7eb66cfdc885).

**The turn.** While the coordinator was making the cuts, he wrote (fede24b5-a148, 08:04:55, read 08:05:22): "But some provenance is warranted. Is this only in the history? What do the instructions tell you? I don't want to reinvent a new process or contradict myself." The cuts in eleven entries were committed at 08:05:05, before that message was read (`4df930d355`, 5e212281-2277). Only then did the coordinator look the rules up, and it found that two of its cuts were wrong (211f2fc0-d0c4). It restored them (`686063c379`):

- P-182: the way to repair is "the coordinator's proposal, to which the curator answered 'OK'". This mark had been put in on purpose the day before, 18 seconds after the entry was first written (`eb40d3bf3d`).
- P-98: "The curator took it on the coordinator's recommendation." The sentence after it, "It stands and blocks no work", stayed out as status.

Both briefs had named the wrong thing: they listed "on whose recommendation" among the clauses to cut, so the scout called both marks clear cases. The coordinator itself had named both from memory as things to cut (3208d2ce-5b9f).

**What holds since.** How a decision came about (when, in which batch, what he first leaned to, what stood before) goes to the history. What stays is its ground, also a dated team text or a measurement, and the few words that say whose the choice or the wording is: a short yes of his to a long message accepts its gist, so what the coordinator proposed stays marked as its own. The first two are in `record.md`; the last is in the hook `curator-words-reminder.sh`, which fires on writes to the decisions. He did not reply to this answer; he went on to another matter (de4863eb-c632). His last words near it were whether "that Opus review" was still running (22a394d6-cf55, 08:28), and he was told that the pass had been stopped and the cuts were in (6b98d8ac-22ab).

**What came of it.** Nine entries stayed shorter (P-48, P-57, P-71, P-84, P-91, P-157, P-160, P-162, P-166), besides P-180. No skill was changed for it. Both restored marks still stand in POSITIONS on 31 December. The rule on proposals now stands in the coordinator's skill too ("A line that says what he decided says that, and no more").

## The account held against the days

The account and my page tell the same course, and I found no wrong turn in it. I checked its particulars against the messages, both briefs, the scout's report, the four commits, the landing's commit and the raw transcript. The counts hold (6 clear clauses, 10 doubtful entries, 5 of them cut, 5 kept), and so do the three firings of the hook in the quarter of an hour before the scout's brief (07:49:44, 07:56:58, 07:59:46) and the one right after the cuts (08:05:08). My page first said 11 doubtful entries, as the coordinator had told the curator; the scout's list has 10, so the account was right and I have corrected mine.

**What it has wrong or what misleads, the weightiest first**

1. **"open" describes the skill of 8 December in the present tense, and that skill is gone.** It says that the coordinator skill asks for a proposal to be marked "until the curator says yes", and that only the hook says what a short yes leaves marked. Both were true on that day. Since the rewriting of 25 December (`91fccf8516`) the words "until the curator says yes" are no longer in the skill. `SKILL.md` now says, under "A line that says what he decided says that, and no more", that a yes to one point is no yes to the whole message, and that a proposal stays marked as the coordinator's until he takes it up. A reader months later would look for a sentence that is not there, or propose a rule that exists. One half of the point still holds and is worth keeping: a worker who is sent through the decisions gets neither the hook nor the coordinator's `SKILL.md`, and `record.md` still says that how a thing came about goes to the history, without naming this exception. If accounts are meant to stop at their last day, "open" needs at least "on that day".

2. **The headline has the order and the number slightly wrong.** It says that clauses "were cut from ten entries after a short scan". P-180 was cut before the scan, at the curator's word. The scan led to cuts in eleven entries, of which nine lasted. "outcome" has it right. Whoever reads only the headline takes away a false count, but would do nothing differently.

3. **How the curator came to see the clause is told a little wrongly.** The account says that the curator "had the new sentences quoted". The curator asked only where one change stood, the one to the numerals decision (794af5d7-4a22). The coordinator quoted the change to P-180 unasked, together with the others (6856fe29-0faf). This matters a little: the fault was found because the coordinator showed the exact new words of each decision that it had changed. That is a habit worth copying, and the account hides it.

**What it lacks**

- It never says in one sentence what to do in the like case: look up what must stay before writing the brief of a scan that cuts, and put that into the brief as an exception. A reader can conclude it from the end of "course" and the end of "method", which tell the same fault twice.
- Nothing else that would change anything for either reader.

**What it has that could go**

- The list in "method" of what was cut and what was kept, entry by entry, takes two paragraphs. The kinds of clause are useful to somebody who judges such clauses. The five kept entries with their reasons are useful too, as examples of the limit. The numbers of the cut entries serve only somebody who looks up one of them, and the history file has them.

**What it has better than my page**

- It found that the hook's text, which holds the very rule that was broken, had come three times shortly before the scout's brief and once more after the cuts, and was not acted on until the curator asked. My page only names the hook. This is the strongest finding of the episode: a reminder that comes often is not thereby followed.
- It says outright that the scan did not fail and that the brief did, and that the scout's column for doubts could not help, since the brief had already settled the matter.
- It shows how a story is turned into a present statement (P-71, P-160), which is the hard part of such cuts.
- It found that the landing three hours later kept the mark on purpose. My page has only that the mark still stands.

## The three things

**Would somebody who was there find the days again?** Yes. The clause and its wording, the question what a reader is to do with it, the change from the Opus pass to the scout, the objection that some provenance is warranted, and the two marks put back are all there, in their order and with their causes.

**What would somebody with the like work do differently because of it?** Sent to clear the decisions of provenance, they would keep the words that say whose wording an entry holds, and would write that exception into the brief. They would send a small scan that only lists, and judge the finds themselves. They would also know which kinds of clause go and which stay. Because of "open" they might also search the skill for a sentence that is no longer there.

**Grade: 4.** It is right in its course and causes, and useful. It needs the tense and the date of "open" put right, and two small corrections, in the headline and in "matter".

**What in the way it is built brought the faults about.** "open" is written in the present tense about texts that change, and nothing in the form asks on which day the statement held. The headline presses the count of the whole episode into a sentence about the scan. The lesson is spread over "course" and "method" because the form has a place for how a thing is judged, but none for what to do next time.
