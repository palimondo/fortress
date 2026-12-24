<!-- How new talk gets its marks while it goes on: first for the curator, in plain words, what happens when, what a day costs, where to see it and what can go wrong; then for whoever decides about it or mends it: what switching on takes, the decisions with what they rest on, the trials with their numbers, what is weak and what was left. Built and tried on the night of 24 December 2026 on the branch wip/new-talk, by the curator's yes of 22:25 UTC. Switched off. -->

# New talk gets its marks

## For the curator

Our newest talk can now be marked while we talk. It's built, it's tried on a copy with this evening's talk, and it's off. It goes on when you say so. I'd switch it on: the trials showed nothing that speaks against it.

**What happens.** Our backup runs after each of my turns, as always. Once it's done, a small program will look how much of our talk has no marks yet. When that's about 38,000 characters, an hour or so on a busy day, it has this stretch read by the same three models that read our older talk. That takes five to six minutes in the background, and no turn waits for it. When a compaction ends a part of our talk, the rest of that part gets read after my next turn. Marks that are there stay as they are. The next stretch only adds its own.

One thing is better than in the older marks. The models now also get to see what was said earlier on the same topics. So the marks can tell that a new rule of yours replaces one of last week, or that you've had to say the same thing before.

**What it costs.** About 50 cents for a stretch, at list price. Today had fourteen stretches, so a day like today costs about 7 dollars. Such a day is about a fifth of a percent of our week, and twice that once the doubled limits end on 4 January. If a day reaches 15 dollars, the program stops until the next day. I set that number, and you can change it.

**Where you see it.** There'll be a table on GitHub that you can open on your phone, with a line for each run: when, which talk, the price, and whether it failed. I see the same with one command. And each answer that I get from the marks now ends by naming the talk that isn't marked yet, so I can't forget that something is missing.

**What can go wrong.**
- **It stops in the middle,** because our limit is hit or the machine restarts. Then it takes the stretch up again later, and doesn't pay twice for what was already answered. I killed a run in the middle to try that.
- **It never starts, and nobody notices.** A program that doesn't run can't tell us so. That's why my command, and each answer from the marks, counts the talk itself. If too much of it has no marks, it says "trouble".
- **After a compaction there's a gap.** For some minutes the end of the old part is neither in my context nor marked. In that time I have to read it up in the conversation.
- **The readers make mistakes,** as they did with the older talk. The pointers to earlier days are new, so I checked the fourteen that one morning gave: eleven are right, three are wrong or doubtful.

## What switching it on takes

1. The branch `wip/new-talk` comes to `main`. That changes nothing yet: the running copy of the backup doesn't know the step, and the settings say "off".
2. The changed `backup.sh` goes to the place where it runs, and is committed on the backup's branch:

       cd /home/user/fortress-transcripts-blinded && flock .backup.lock install -m 755 /home/user/fortress/explorations/coordinator/transcript-backup/backup.sh scripts/backup.sh && flock .backup.lock git commit -q -m "The backup starts the marking of new talk" -- scripts/backup.sh

3. In `.claude/skills/coordinator/scripts/annotate/new-talk.json`, `"on"` becomes `true`, on `main`.
4. After the next turn, `new_talk.py --state` shows the first run. It reads what has gathered since 18:41 UTC on 24 December. If that has become much, it takes more than one day over it, since it stops at 15 dollars a day.
5. The boot in the coordinator's `SKILL.md`, "The transcript backup", gets a line: "Run `scripts/annotate/new_talk.py --state`, and read its second line. If it says TROUBLE, look into it." I didn't put it there, since that file wasn't mine to change.

To switch it off, `"on"` becomes `false`. A run that is at work ends its stretch.

`.claude/settings.json` stays as it is.

## The decisions, and what they rest on

**1. A part that goes on is cut like one that has ended.** A stretch ends before a message of the curator's, where the next exchange would make it too long. So the cut depends on nothing that comes later. I let all 250 parts with a word of the curator's grow turn by turn, by script: 4,927 messages and 9,450 texts, 514 stretches. Each message and each text came into exactly one stretch, and 236 of the 250 parts were cut just as in one go. After a turn 17,000 characters wait on average, and never more than 38,000.

**2. How far a part is read stands in the marks themselves,** in the first line of its file: `until`, the last message or text that was read, and `known`, the last record that there was then. There is no list elsewhere that could contradict them. The second field is there for comments on pages: they keep the time at which they were written, so one that comes in late stands before what was read. Without it 35 of the 14,377 messages and texts would have been passed over.

**3. All passes run for each stretch.** None has to wait for the end of a part. I read the morning of 24 December again as if it were growing, in four stretches, from the answers that the first pass had given for the stored marks. So only the later passes differ. To know how much two runs differ anyway, I ran the later passes over the whole part once more:

| 27561e72, 139,000 characters, 776 points | Stored against growing | Stored against a second run in one go |
|---|---|---|
| Points with the same range | 748 | 750 |
| Of these, with the same act | 746 | 748 |
| How it is meant: `standing`, `deferred`, `uncertain`, `negative` | 0.76, 0.88, 0.94, 0.82 | 0.74, 0.83, 0.90, 0.89 |
| Of 59 repetitions, the same pair | 42 | 46 |
| Of 30 replacements, the same pair | 26 | 24 |
| Pairs of points that share a topic in both, of those that do in one | 74 of 100 | 74 of 100 |
| Known to be owed that morning, on the list | 19 of 20 | 19 of 20 |

So growing costs no quality that could be seen. It costs an eighth more money: the later passes took 86 cents in four stretches and 63 in one go, the first pass 1.22 dollars both times. From stretch to stretch not one stored point changed: 201, 390 and 603 points were held against the next state, with act, places, topic and gloss. Six points came into older texts, each with a new number, where the curator went back to words that no point had held.

**4. The two lenses are the only home of the marks.** The files of the passes are made from them where they lack. I made them for all 157 parts that were stored by 23:28 UTC and joined them again: the same lenses, byte for byte. So a pass can be made anew for each stored part (`annotate.py ARGS.json --anew STEP ID`). I tried that on one part with a new working folder: 59 points, all with their numbers.

**5. New talk finds the old points, by its topics.** The pass that looks for repetitions saw only the points of its own part. None of the 3,022 repetitions that were stored at 22:45 UTC leads into another part. For new talk the topics are now asked for first. Then this pass gets the 100 points before the stretch, also from the part before, and up to 80 older ones on the same topics. On the morning of 24 December it found 14 repetitions and replacements in older parts, back to 22 December. "Two copies may run together" takes the place of "one at a time" of two days before. "I answer only when the curator says done" had been promised the day before. Eleven are right by my reading. It costs 2 to 3 cents more for each stretch. This is no search over the whole of a matter: that is what the branch `wip/topics-across` tries.

**6. It starts behind the backup,** as the curator had agreed, and lets go of the backup's lock at once. It has a lock of its own. `backup.sh` doesn't start it from a headless session or once the session's proxy is gone. Its own sessions read no settings, so they have no hooks.

**7. One stretch after another, and each is stored whole or not at all.** A step without an answer ends the run. The next start waits 5 minutes, then 10, up to two hours. A run that takes longer than 40 minutes is stopped, since a session that never comes back would hold the lock for good.

**8. Trouble is reckoned from the talk.** If more than one and a half stretches are unmarked, or a part that ended an hour ago, `--state` says TROUBLE, and so does the last line of each answer of `marks.py`. That also catches a hook that isn't there.

**9. The record of the runs goes with the marks:** `annotations/runs.tsv`, which GitHub shows as a table, at https://github.com/palimondo/fortress/blob/transcripts-blinded/workbench/annotations/runs.tsv once the first run is pushed. A run's line and its marks are pushed by the backup after the next turn.

## The trial on real new talk

On a copy, started by the changed `backup.sh` with stand-ins for the backup itself, at 23:08 UTC: the talk of 18:41 to 22:27 UTC, which nobody had read.

| Stretch | Characters | Points | Minutes | Dollars |
|---|---|---|---|---|
| 1, killed in the fourth minute and taken up again | 26,119 | 189 | about 5.5 | 0.54 |
| 2 | 32,453 | 163 | 4.8 | 0.44 |
| 3, the end of the part | 809 | 8 | 0.9 | 0.12 |

- **The hook's call** came back after 0.05 seconds. The backup's lock was free while the run was at work.
- **After the kill** the next start went on in the step that had been cut off. The first pass, 30 cents, wasn't paid again.
- **Over the part that still went on,** at 23:34 UTC, with the final program: too little had gathered, so I set the stretch to 8,000 characters for this try. Two stretches of 4,669 and 4,106 characters were stored for 22 and 20 cents, and the part stayed open. So small stretches cost three times as much for the same talk.
- **What `marks.py --owed` then knew:** the README, the hook and the trust-but-verify of this evening, with the promises on them. The older questions behind them stood there too, from the parts before.
- **A look that finds nothing to do** takes 3 seconds.
- **A session that never answers:** tried with a stand-in and a short deadline. The run ended, the reason stood in the state, and the next start waited.

The first pass costs 20 to 30 cents, the topics 7 to 11, the repetitions about 10, the others 3 together. The topics get dearer as their list grows: 809 narrow ones at the trial, 995 at 23:30 UTC. All trials together cost some 3 dollars.

## What is weak

- **The gap after a compaction.** The step runs at the end of the first turn after it. To close the gap, the hook that already runs after a compaction (`after-compaction.sh`) could start the step as well. I left that alone, since the order was the backup's hook. It would be one line.
- **After a `/clear`** the end of the old part waits some hours, until the session's own transcript has taken the records in. Until then the part counts as open.
- **A small rest costs much for its size:** 12 cents for 809 characters, since each step brings its whole question.
- **The table on the phone lags** by a turn.
- **The transcripts of its sessions go into the backup,** nearly 1 MB for a stretch, as with the older talk.
- **One reading each.** That two readings of the same text differ by some points in 100 holds here too. I compared the later passes, not a fresh first pass, because its question is the same to the letter.

## How it was tested

`test_marks.py` has the whole course on an invented talk: a stretch at a time, nothing twice, a limit that is hit, a killed run, two at once, the switch, the day's limit, the end of the part, the way back from the lenses, two messages in one record that lie in two stretches, a late comment. `test_workbench.py` has the marks that move with their part after a `/clear`. `check_forms.py` gives the same 163 lines with the programs of `main` and of the branch. The reading of the older talk, which still ran, is stored by the branch's program without a changed file.

The scripts of the trials lie in `/tmp/claude-0/s/942566632896/scratchpad/new-talk/`, with the copies that they made.
