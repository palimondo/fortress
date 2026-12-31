# The held list is cut, 2026-11-16

## The days, written before the account was opened

The held list (`explorations/coordinator/HELD.md`) keeps each point that the curator raises until it is worked through. A rule about the coordinator's work stays there "until its skill holds it". The coordinator reads the list whole at every boot. The skill said how a line comes onto it, but not who takes a line off, or when. So it grew: about 14K characters on 12 October, 38K on 5 November, 107K on 15 November, 143K in 257 lines on the evening of 16 November. On that day alone 33 lines came and none left.

The size had been seen before. On 10 November the coordinator measured the list at 32K tokens of a light boot, called it "the one piece worth cutting", and offered to move the acted-on lines to a history file after climb batch 30 "if you say yes" (67a8e266-1b1f). The curator did not answer, and nothing was done. On 16 November at 13:21 it told him that a full boot had cost about 430K tokens, the list about 55K of them (9f7f0ced-8587). The analysis filed at about 14:20 (`postmortem-2026-11-16-light-boot/ANALYSIS.md`) measured 45K for the list, and noted that its trim waited for him.

At 20:36 the coordinator reported that the light boot had cost 104K tokens, not the 50K to 90K that it had told him, with the list the largest part at about 45K (0f3e30b1-15e1). It was also waiting for his answer on four new hooks. At 20:41 he answered both: "everything here is growing, and we are unable to cut down those lists. Health list [held list] is big. Skills are growing. Ledger is growing." He wanted no new hooks: the coordinator must load what the skill's router names (806253a9-ca86).

This time the coordinator did not ask. It searched the transcript for the offer of 10 November by the word "trim" and found nothing. It wrote a brief, and at 20:43 started one worker on Fable at medium effort (a63562aeda760fda3). It told him the plan: sort, check a sample, cut the done lines, report the two sizes; git keeps every line (a85cc7cc-8c2e). The brief asked:
- Look for each point at its home (a skill's text, POSITIONS, a commit, an event that is over), and do not trust the line's own claim.
- Sort into done with its home, still owed with its owner, and cannot tell with the reason. What cannot be shown to be done is still owed.
- Keep the two sections of the same day whole and unchecked. Reword, merge or shorten nothing. Write only to the scratchpad.

After eight minutes the worker gave back 174 done, 61 still owed (34 of them the unchecked lines of that day) and 22 cannot tell. It named its five weakest "done" calls. It also reported something not asked for in so many words: four or more kept lines that the skills still contradicted, and which older lines were owed to the skill writer (11) and to a record writer (3).

The coordinator opened some of the named homes, checked by script that every kept line was unchanged and in order, put back four of the weak calls, and committed `1732c36710` at 20:52, nine minutes after the start. The list went from 143K characters and 257 lines to 63K and 87 (148f86d0-c6b3). It told him that 174 lines had left. The file shows 170, since four of the 174 were put back. It expected the next light boot to cost about 25K tokens less. He did not answer on the cut. The skills and the ledger, which he had named too, were not taken up in that reply.

What came of it:
- The contradictions and the owed lines went to the skill writer the same night. "Read a worker's final message yourself" left the coordinator skill (`8b16560989`), and six held points went into `fortress-repo` (`aa37099570`). Three changes went to him as drafts (276f65ab-0b5e). The next morning he rejected the one on the register and approved two.
- The cut gave no rule by which a line leaves. The lines that were settled that night stayed on the list, and new ones came: 92 lines at 23:28, 116 lines and 82K characters on 24 November. Then three workers sorted it again and found 88 of 119 points settled. A scout named the cause: "the skill never had a rule for when a line leaves the list. Lines only left at three big trims" (6add8570-19f7). So the cut was a good repair of the size and left the cause in place.

## The account held against the days

The account is `episodes/11-16-held-list-cut.yaml`. I checked its figures at their sources: 257 and 87 lines, 143K and 63K characters, 170 lines gone, 45K of 104K tokens before and about 20K after, 92K characters on 10 November, eight minutes and 42K tokens for the worker. All are right.

**What it lacks or has wrong, the weightiest first**

1. **Its `open` is out of date by the end of its own day, and so it misses the best lesson.** It says "Eleven older lines waited for the next change of the skills". That was so at 20:52. By 23:20 that change had come. `8b16560989` and `aa37099570` settled most of the eleven: the probe's patch, a test case in one file only, the short assertion message, the script that switches the tiers, the check of a stopped worker, "Read a worker's final message yourself", and three remarks of 9 October. A line on a review asked for as a whole was a draft for the curator. The account names both commits, but only as the repair of the contradictions.
   Yet none of these lines was taken off the list. From the cut until the morning of 24 November every commit to `HELD.md` only added lines, but for two that replaced one (`git log --numstat`). So three hours after the cut the list was already filling with settled lines again, although their homes had just been reached and the coordinator had the worker's sort at hand. This shows what the account only states in general, that nobody takes a line off.

2. **It does not say that the cut did not last.** `worked` ends two hours after the cut, with the list at 20K tokens. On 24 November the list had 116 lines and 82K characters. Three workers sorted it again and found 88 of 119 points settled, among them nearly all of the lines of 16 November that this cut had kept unchecked. The coordinator then named the cause: no rule said when a line leaves, and "lines only left at three big trims" (6add8570-19f7). This is after the account's day, and another account covers 24 November (I did not open it). But a reader who finds only this one takes the sort for the remedy. One sentence in `worked` or `open`, with a pointer, would prevent that.

3. **It reads as if this was the first cut.** The list had been cut on 13 October (93 lines closed) and on 3 November (80 lines struck), as the evidence of 24 November shows (`postmortem-2026-11-24-held-list/evidence/held-list-origin.md`). `why` tells only of the offer of 10 November. That the list had been cut twice and had filled again is the stronger ground for a rule on leaving.

4. **The sizes told to the curator are not explained.** The account rightly says that 170 lines went. The chat message and the commit's title say 174, because the coordinator did not subtract the four lines that it had put back. Somebody who looks up `1732c36710` finds another number than the account's, with no word on why. Half a sentence is enough.

5. **Small: the check of the sample is told a little too strongly.** The coordinator looked up four of the listed lines, at five places in the skills and POSITIONS, and saw the first 260 to 300 characters of each place. "Looked up five of these" should be "four". It also checked by script that each kept line was unchanged, in its order, and that the sections of that day were whole. The account leaves this out, and it is the cheap check that somebody else would want to copy.

**What it has that is not of these days' matter:** nothing that disturbs. The long passage on the four contradictions in `done` belongs here, since they came out of the sort. The fourth, on the default of a question, takes four sentences and could take two.

**What it has better than my page**

- `why` is better. It knows that the boot note carried the offer of 10 November as "not answered" for six days. My page says only that the coordinator searched the talk for the offer and found nothing. The account also separates the two kinds of line: for a rule the skill says when it leaves, for every other point nothing does.
- `method` gives the test for each kind of line as a question that one can use at once, and gives the reason with it: a line whose point has reached its home has no more work to do there.
- It says that the coordinator took the complaint as reason enough and did not wait for a yes. After six days of an unanswered offer, that is what ended the wait.
- It says that the growth of the skills and the ledger was not taken up.

## The three answers

**Would somebody who was there find the days again?** Yes. The complaint, the offer that lay unanswered, the sort, the sample, the lines put back and the size after it are all there and in the right order. They would miss that the skill writer worked off most of the owed lines the same night. They would also miss the setting: the complaint was the answer to a question on four new hooks, and the curator refused those in the same message.

**What would somebody with the like work do differently because of it?** They would write a better brief for such a sort: name the home of each kind of line, look there and not at the line's own claim, count what cannot be shown as still owed, let the worker name its weakest verdicts, and ask what the list contradicts in the skills. They would also act on a complaint and not leave an offer open for days. They would not learn to take off a line in the same commit that brings its point home, or to put the rule for leaving into the skill together with the cut. The account names that gap in `why` and `open`, but as a remark, with no sign that it undid the work in eight days.

**Grade: 4.** The account is true in nearly everything and can be used as it stands. It needs a corrected `open` and one sentence on how the list went on.

**What in its build brought the shortfall about.** The fields `worked` and `open` were filled from the coordinator's closing message of 20:52 (`from: open: 148f86d0-c6b3`), while `done` already draws on the work of 23:00. So the account has two different end points, and the owed lines appear as open beside the commits that settled them. And since an episode ends with its day, the outcome that matters most for a store that fills again, its size a week later, has no field that asks for it.
