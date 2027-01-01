<!-- A count of the coordinator's mistakes that somebody named, by how full its context was, 13 September to 24 December 2026: level at about one turn in three from about 200K to the compaction at 785K, and highest under 200K (126 turns of the older talk, 44 in 100). Named mistakes are too blunt a yardstick to settle the curator's "dumb zone"; he did not order the count, and it is taken apart in `long-context-2027-01-01/WALKTHROUGH.md` (note at its head). Also the 400 judged cases and 3,443 older turns; compactions before and after; the kinds; what points the other way; what the data can't show; a proper test. -->

# Does the coordinator make more mistakes when its context is fuller?

> **Note of 1 January 2027, put right the same day: this count is no answer to the curator's claim, and nothing is decided by it.** It counts mistakes that somebody named. What nobody named is not in it, and the yardstick is blunt: it hardly shows even the three days in October on which the coordinator ran on Haiku. An earlier form of this note said that the count covers only contexts above 250K. That was wrong: the older talk has 126 turns under 200K, with the most mistakes of all, 44 in 100, and 383 from 200K to 300K. Only for the sessions of late December does nothing stand below some 250K, since the boot filled that much. The coordinator started the count; the curator neither ordered it nor checked its method, and was told its result many times as if it refuted him. The session that the curator then asked for (`aa4bb2fe-d071`) has taken it apart: `../long-context-2027-01-01/WALKTHROUGH.md`. The report below stands as it was written.

Made on 25 December 2026 from the marked conversation, 13 September to 24 December. Times are UTC. "K" is a thousand tokens of context.

## The answer

**No, not in what our data can see.** From about 250K up to the automatic compaction at 785K, the share of turns that hold a mistake stays level, at about one in three. That holds in both looks: the judged cases of 15 to 24 December, and three months of older talk.

- **Older talk (3,443 turns, 171 contexts):** fairly sure. A rise of more than some 8 points in 100 between 350K and 750K does not fit the numbers.
- **The nine judged days (588 turns, 25 contexts):** no rise seen, but a rise from 34 to 50 in 100 between 350K and 750K would still fit. By themselves these days can't tell.
- **The model of today, Opus 5.6 (since 22 December, 14 contexts):** the same, no rise seen, and too little to exclude a middling one.
- **Under some 250K nothing can be said** for today's sessions, since the boot fills that much. So this does not show that a boot of 100K would be no better. It says only that more on top of the boot did not show as more mistakes.
- **What is counted is mistakes that somebody named.** Shallower thinking that nobody remarked on is not in the data.

The worst place is the start and not the end: the boot turn itself holds a mistake in 44 to 49 of 100.

## What was counted

- **A turn:** all that the coordinator did from a message of the curator's to the text that ended it. Only turns that answer a message of his count, since hardly anybody finds fault with the others. The boot turn is left out unless named.
- **How full:** the whole input of the turn's last answer.
- **First look:** the 400 cases that the study of the mistakes counted.
- **Second look:** 2,453 cases before 15 December, cut from the readers' marks by the same script that had made the 450.

### Is the place that of the mistake, or of his reaction?

| Of the 400 judged cases | |
|---|---|
| the list names the message or the work that was wrong | 280 |
| the list names only his reaction or the admission, but the marks have the place | 50 |
| I found the place by reading, without seeing how full the context was | 33 |
| no single place, but the same context shortly before; the text before the reaction stands for it | 24 |
| no place: older than these days, a worker's, or not to be found | 13 |

- I read 36 of the 280 beside their passages. About five point to a neighbour and not to the mistake itself.
- It matters little. Half of the reactions come within 8 minutes, 92 of 100 in the same context, and by then the context had grown by 11K (median).

## The plain numbers

Turns that answer him, without the boot turn. In brackets: how many turns.

| Context | Judged, 15 to 24 December | Cases for 10,000 characters written | Older talk | Cases for 10,000 characters |
|---|---|---|---|---|
| under 200K | | | 44 in 100 (126) | 4.3 |
| 200 to 300K | | | 35 (383) | 3.4 |
| 300 to 400K | 39 in 100 (93, five of them under 300K) | 4.4 | 32 (712) | 3.3 |
| 400 to 500K | 36 (192) | 4.6 | 34 (727) | 3.7 |
| 500 to 600K | 31 (168) | 3.6 | 31 (686) | 3.4 |
| 600 to 700K | 28 (72) | 3.6 | 30 (550) | 3.4 |
| over 700K | 37 (63) | 4.4 | 28 (259) | 3.5 |

With all turns, messages, points or tool calls as the denominator the picture is the same or falls (`rates.py`). The first study's 40 in 100 at 300 to 400K had the boot turns in it.

## With the other causes held fixed

Change in 100 turns for each further 100K. In brackets the range that fits the data (95%).

| Compared within | Judged | Older talk |
|---|---|---|
| nothing held fixed | -2.0 (-5.9 to +1.8) | -1.6 (-2.7 to -0.4) |
| the same day, with length, calls, his hours, night | +0.1 (-3.7 to +3.9) | -1.2 (-2.5 to 0) |
| the same context, with the same | -2.8 (-7.5 to +1.8) | -2.2 (-3.8 to -0.6) |
| the same clock hour, with length and calls | +1.3 (-5.3 to +7.8) | -2.2 (-4.5 to 0) |
| the same context, without its first and last three turns | -1.2 (-8.1 to +5.7) | 0.0 (-2.2 to +2.1) |

- **The slight fall in the older talk is no gain of a full context.** It comes from the two ends: more fault-finding just after a boot, less in the last turns, where the talk winds down to "compact now". Without the ends the line is flat.
- **The hours.** Neither the length of the talk so far nor the time of day goes with more named faults. At night there are 5 fewer in 100.
- **The same subject** (both looks together, 3,638 turns with 933 narrow topics): -1.1 (-2.4 to +0.2). Same subject on the same day: -1.6 (-3.7 to +0.4).

### Just before a compaction against just after it

The same evening, the same matters, the same man. Turns 8 to 4 before it, against the first five after the boot.

| | Compactions | Before | After | Difference |
|---|---|---|---|---|
| Older talk, automatic ones, which come whatever he thinks of the work | 21 | 35 in 100 at 637K | 32 at 405K | +3 (-9 to +16) |
| Older talk, his own and `/clear` | 108 | 30 at 506K | 36 at 329K | -6 (-13 to 0) |
| Judged, all | 18 | 39 at 546K | 37 at 413K | +2 (-11 to +15) |

So a compaction did not make the next turns better.

## The kinds

- **A rule or an answer in hand and not used** (kinds 2, 3, 6, 9: 143 cases): no more when fuller. In the same context rather earlier than later: -4.1 for each 100K (-8.1 to -0.2). Middling sure.
- **A wrong statement or a misreading** (1, 7: 108 cases): level, -0.9 (-3.1 to +1.4) in the same day. Over the older talk his "you misread me" is level too, at 3 in 100.
- **A text that he can't follow** (5: 37 cases, only 18 turns here): too few to tell. In the older talk, where he said it in 10 of 100 turns, it falls a little: -1.4 (-2.4 to -0.4) in the same context. Fairly sure of no rise.
- **Acting without his clear yes** (10): the first study saw it at the full end, and that is right for these days: 10 of 15 turns lie over 600K, where 25 of 100 turns lie. **It does not hold up.** In the older talk I found 19 such occasions by reading, and 3 of them lie over 600K, where 24 of 100 turns lie. Within the same context the nine days show nothing either (p 0.6). It is one of twelve kinds that were looked at, so one that stands out by chance is to be expected.

## A sign that he has no part in

Failed tool calls, over 35,584 calls since August. For Bash 0.9 of 100 fail at 300 to 400K, and 0.9 over 700K. Reads fail less often in a fuller context. This shows slips of the hand and not judgement.

## What points the other way

- **His no against his yes.** Of the turns since 15 December that he answered with a fault or with a yes, the faults are 67 of 100 under 400K and 94 over 700K (15 of 16 turns): +4.0 for each 100K in the same context (+0.9 to +7.1). In the 1,276 older turns it is not there: -1.1 (-3.5 to +1.3), and for Opus 5.6 alone it is not distinct. I looked at several dozen comparisons, so one or two like this come by chance. It is the first thing to look at again.
- **Over 700K in the nine days:** 37 in 100 after 28. Against the turns under 500K of the same day it is +11 (-2 to +23); in the same context +2 (-11 to +15). All 42 such turns of Opus 5.6 come from four contexts. In the 26 contexts of the whole talk that have five turns or more on both sides of 700K, 12 are worse above it, 13 better, and the mean difference is 0.

## What this can't show

- **Mistakes that nobody named.** If he reads less closely late in a context, a real rise could be hidden. His yes comes about as often throughout, which speaks a little against it. He does see how full the context is and expects the dumb zone, which would push the numbers the other way.
- **The work may differ.** With a full context the coordinator may send hard work to workers or put it off. Length, calls and subject only catch a part of that.
- **The second look is another time, not another method.** Its cases come from the same kind of marks as the 450. Of 40 older cases that I read, some 8 are no real fault (a wish, a worry, a fact asked for), and 3 of 33 places are wrong. For 595 of the 2,453 the place is unknown; there the text before his reaction stands for it. Left out, the older talk falls a little more, because places are lost more often late in a context.
- **The 67 known cases,** which were not made from the marks (held list and failure lens), show no slope either: -0.3 (-2.7 to +2.1). They lie in the same nine days.
- **Several models** spoke in the older talk. Fable 5.1 falls (-3.9), Opus 5.5 falls a little, Fable 5.2 is level, Opus 5.6 is at +1.0 (-3.3 to +5.3), and Fable 5 at +1.8 with only 167 turns, all by the same day.
- **Statistics.** Cases of one context hang together, and the ranges take that into account. The models are simple straight lines; the bands above show no bend that they hide, but for the two ends.

## What a proper test would look like

1. **The same question at three sizes.** Take real contexts that ran to 750K. Copy the session as it stood at 350K, 550K and 750K, and put the same question to each copy.
2. **Questions with a known answer that all copies have in hand:** a decision or a rule that the boot loaded, and the messages at which it went wrong, with the talk before them cut to three lengths. The 28 questions of the memory study and the 400 cases are the stock.
3. **Real talk as filling,** not padding, and a fourth arm: the same question right after a compaction. That measures what he has to choose between, a full context or a forgetful one.
4. **Judges who don't know the size,** by a key written before.
5. **How many:** with 34 in 100 wrong at the start, about 95 questions for each size show a rise of 20 points, and about 370 a rise of 10. The same questions at each size bring that down. 370 answers at each of the three sizes read some 610M tokens, nearly all from the cache.
6. **For nothing:** new talk is marked anyway. After about 40 more days like these nine the same scripts could tell a rise of 10 points for the model of today.

## Earlier studies

None is on file: the index has no line for it. The post-mortem of 20 October names the dumb zone as his explanation and leaves it open (`explorations/coordinator/postmortem-2026-10-20-record/REPORT.md`). The study of the mistakes had said "a full context as such is not the cause", fairly sure, from plain counts; this bears it out, and takes back its hint on acting without a yes.

## The scripts, in `evidence/`

They only read the repository and the workbench. They need Python with numpy, pandas, scipy and statsmodels; I removed the environment again.

- `base.py`, then `cases.py dec 2026-12-15T23:02 2026-12-24T15:24` and `cases.py all 2026-09-13T20:44 2026-12-24T22:27`, `judged.py`, `turns.py`: the tables. `placed.py` holds the places that I found by reading.
- `rates.py`, `model.py`, `robust.py`: the numbers and the ranges. `around.py`, `around2.py`: compactions. `since.py`: fullness against time since the boot. `subject.py`: subjects, his hours, the 67 cases. `kinds.py`, `noyes.py`, `noyes2.py`: the kinds. `signs.py`: other signs, failed calls. `newest.py`: Opus 5.6 and what points the other way. `missing.py`, `checkplace.py`, `star.py`, `seek.py`: the check of the places.
