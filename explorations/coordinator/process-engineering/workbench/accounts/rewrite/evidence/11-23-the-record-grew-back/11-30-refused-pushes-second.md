# The workers' refused pushes, 30 November 2026

## The day, from its sources (written before the account was opened)

**What brought it up.** Workers commit on `main` and push three refs (`main` and two mirror branches) with one atomic command that the worker skill's committing part gives. The session runs in auto mode, where a model of the platform judges each call that no allow rule covers. It refused one worker's push on 29 November at 16:58 and another on 30 November at 04:01. The coordinator pushed for them and reported it to the curator each time (11ff2585-0713, eace8608-5523). At 04:23 the curator wrote "Workers should commit. You push. What do skills teach workers and coordinator?" (46a161ff-5ec1).

**A question was taken for a rule.** The coordinator answered that the skill has each worker push for itself, then recorded "a worker commits, and I push" as the curator's rule, in the held list and the boot note (7b04c16a-077a, 7924793d-e1e5). The curator asked on what grounds the check refuses (6cb8f0af-ea60). The coordinator did not know, offered a guess, and said that the guess supported "your rule" (073c5e98-fe37). The curator took it back: "Not necessarily. I'm trying to debug the refusals. … that was my recollection failure. Don't make that onto rule yet." They named the two cases to tell apart: a sporadic refusal that the coordinator makes up for without raising it every time, or an instruction that must change. "Figure out which is it." (0aad5785-2b40). The coordinator corrected the notes and sent a scout to count (7f1ab7d4-097d).

**The first cause, and how the count weakened it.** The curator remembered an allow rule: "Didn't we talk about that before?" (0f54a6e4-39af). On 19 October six exact rules had been added for three separate pushes. On 5 November the skill changed to one atomic push (`8580e0100a`), and nobody changed the rules. The coordinator called that "the cause" (9ddb4881-0844). At "Yes, add that rule" the rule for the bare atomic command went into `.claude/settings.json` (9b102abc-baf0, `c455506e49`). Then the scout's count came (`push-refusals-2026-11-30.md`): no refusal among 530 worker pushes from 15 to 28 November, with no matching rule, and 2 among 138 on 29 and 30 November. So the stale rules explain only why a push reaches the check, not why it refuses. The coordinator said so, and called it the sporadic case (724d9184-c646).

**A line for the skill writer.** The coordinator had put on the held list that rule and command must change together. The curator asked: "Is that really helpful or are you just wasting tokens out of habit?" (9d8d983a-57e4). It was dropped as "mostly habit" (724d9184-c646).

**It went on with the rule in place.** At 09:09 the worker that removed the fix of row 932 was refused, and then pushed `main` alone, which the skill forbids after a refusal. The coordinator pushed the mirrors and said it would look at the exact command (44af7d2e-4fbd). It did not look. At 10:36 the worker of the compile ladder was refused twice and stopped. The coordinator pushed and wrote "I owe you the reason why the rule does not cover workers" (9814636f-8469). The curator: "Do you need a triple stamped permission to find out?" (392709ee-5301).

**The second cause.** It took one call of half a minute to read the commands of seven workers (a7830001-915e). None had typed the bare command: they added `; echo rc=$?`, a pipe to `tail`, a `cd` or a `timeout`. The rule had only ever covered the coordinator's own pushes. The coordinator proposed a sentence in each brief. The curator refused that: check whether the skill gives the command in the permitted form, "And if they need the exit code, then let's add it into the permissions and make them execute that form." (c80191bc-5fcd).

**The skill's sentence.** The coordinator found in the skill "A refusal shows as a line that starts with `!`, and as a non-zero exit", kept it, and added a list of what not to do: no `cd`, no `timeout`, no pipe, no `; echo` (`9abf185712`, d26a8553-1a3e). It also said what it could not prove: by the documentation a compound call is split and `echo` and `tail` need no rule, so the workers' forms should have passed. The curator: "Your instructions are making the call longer and longer." The sentence on the refusal "is what's triggering them to fudge with the command"; strike it (845934da-9392). Three minutes after the first edit the old text stood again, minus that sentence (`d4a0405705`, ff574666-f8a9). That is the last word on it in the talk of the day. The boot note kept one test: if a worker that runs the bare command is still refused, tell him (`9317aada34`).

**What came of it.** From the workers' transcripts: of the four workers that pushed `main` that evening, with the new text read, three ran the bare command and passed; the fourth still added `; echo "exit $?"` and passed three times. On 2 and 7 December most workers again put a `cd` or a pipe around it, and none of those I read was refused. So the bare form passes, but the strike did not end the additions, and an addition does not by itself bring a refusal. On 8 December a push with `; echo rc=$?` was refused, and the coordinator, which had let both notes drop, offered to add the rule that already stood there. The curator had to recall the whole matter (74ce0a7e-9e65, f2851817-ddaa, f3a78cad-e80b). The echo form then became a second rule, as a fallback, and the skill got one positive sentence: the Bash tool reports the exit code itself (b2dc0a62-4a01).

**Not to be mixed in.** At 16:04 the check refused a worker's `git commit`, not a push, in the experiment without the skills (aa16387c-cf32).

**For a colleague who takes over.** Why the check refuses one push and passes its twin was never found. When a rule does not seem to work, read the command as it was typed before anything else. A wording that makes agents want something (here an exit code) is taken out, not fenced with prohibitions. A question of the curator's is not a rule.

---

# The account, held against the day

The account `11-30-refused-pushes.yaml` tells the same day as my page, in the same order, with the same turns. I checked its figures, times, commits and worker IDs in the places named below, and found one sentence that misleads and none that is plainly false. The weightiest comes first.

## What it lacks

1. **The matter came back on 8 December, and the account ends as if it had not.** It says in the present tense that the settings hold one rule for the atomic push, and that "No text says that the rule and the skill's command must be changed together." Both held on 30 November. Since 8 December the settings hold a second rule, for the command with `; echo rc=$?` (`6955dd6de5`), and the worker skill's `references/sources.md` says that a change of the command changes both rules in the same commit. The skill's push step now says to send the command alone in a Bash call, and that the Bash tool reports a failure by itself. A reader months later who trusts the account would look for a gap that is closed. It is outside the account's one day, so the day is not told wrongly. But one sentence, "as of that day; taken up again on 8 December", would keep the second reader from the error. It would also tell them the most useful sequel: a worker added the echo again, was refused again, and the coordinator had dropped its note and offered the curator the rule that already existed (74ce0a7e-9e65, f2851817-ddaa, f3a78cad-e80b).

2. **The lesson of the last turn stands only in the course, not in the method.** The method ends with "look in the skill for what makes workers add something". It does not say what to do then, and that is where the coordinator went wrong: it found the sentence, kept it, and fenced it with four prohibitions. The curator's answer was to take the sentence out. A reader who goes to the method alone could repeat the mistake.

3. **The coordinator's guess at the ground, and the use it made of it, are missing.** Asked why the check refuses, it guessed that a worker's context holds only the brief and not the curator's words, and added that this "supports your rule" (073c5e98-fe37). So it argued for a rule that the curator had not made, with a cause that it could not verify. The account says only that it took the remark for a rule. Somebody who was there would miss this, though it is small.

## What it has wrong, or half right

1. **"The two workers of the morning had each had another action refused before, and called that no cause."** The coordinator wrote "seconds before", and "an observation, not a cause" because it could not see inside the check. The transcripts let one say more. The first worker's other refusal was 38 minutes earlier (08:30 and 09:09). The second worker's was an amend that stood in one call together with the push, so the refused action and the refused push were the same call. The two workers refused on 29 November and at 04:01 had no refusal before. So the observation covers at most two of the four, and the account passes on as an open trace what its own sources can close.

2. Nothing else that I checked is wrong. All four reports do name the skill's command without the echo. The counts of 530 and 138 are the scout's. The briefs of 04:38 do say "do not push: the coordinator pushes". The three bare pushes of the evening are at 20:39, 21:12 and 21:45, and the echo that passed three times is worker a0a46a640f5f1c392.

## What is not of these days' matter

Nothing. It leaves out the refused `git commit` of 16:04, rightly, since that was another call and another question.

## What it has better than my page

- It follows the evening's pushes to the workers that made them, and says that nobody told the curator. That is a result which the day's talk never states.
- It sees that three bare pushes that pass prove little, since most pushes pass without a rule. My page says "the bare form passes" and leaves the reader to draw too much from it.
- It says that a worker's report hides the difference and only the transcript shows it. This is the most useful sentence for the next person, and it is a finding of the account's own, from four reports.
- It sets out the contradiction with the documentation as an open question.
- It explains auto mode, the held list and the atomic push where they first occur, so a stranger can read it.

## The three things asked for

**Would somebody who was there find the days again?** Yes. The misread remark, the remembered allow rule, the cause that the count took back, the promise to look that was not kept, the half minute that it then took, and the edit that was undone three minutes later are all there, in order and with their reasons. The curator's impatience is told in plain sentences without their words, so the tone of the morning is fainter than it was. "When the curator asked why it did not simply find out" stands for "Do you need a triple stamped permission to find out?"

**What would somebody with the like work do differently because of it?** They would read the refused and the passed calls as typed, and lay them beside the rule, before they explained anything or added a rule. They would not take a rule that is in place for a rule that matches. They would look in the instructions for what makes agents add to a command. They would probably also treat a remark of the curator's as a question first. They would not learn from it that the skill and the settings have moved on since.

**Grade: 4.** It is true to the day, complete in its turns and useful as it stands. Two small changes would make it a 5: a mark on what was true only on that day, with the return of 8 December, and the last step in the method (take out the wording that prompts the addition, and add no prohibitions). The sentence on the earlier refusals should be corrected or cut.

**What in the way it is built brought the shortfalls about.** The account is bound to one day, and its outcome and its open questions are written in the present tense without a date, so everything that later days settled reads as still open. The course carries the lessons as story, and the method was filled only with the way of finding the cause, not with the way of repairing it. The sentence on the earlier refusals was taken from the coordinator's message, while the account did go to the transcripts for the evening's pushes and the four reports. The same look would have settled this one too.
