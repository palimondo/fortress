<!-- The design of the coordinator's next hooks, 25 December 2026: two programs to try, neither of them registered, what each did in a replay over old talk, and the four checks that were tried and are not worth building. The report that weighs them is private for now, since it quotes the curator. -->

# Hooks tried over old talk

A hook is worth its place if a program sees its moment, if it says something that the coordinator hasn't in view, and if nothing depends on the coordinator's own judgement of itself. Each check here is one bare session that gets a prepared text. The keys are the lines of the three studies beside this folder (`mistakes`, `agreements`, `way-of-working`).

## Two programs

- `cut_check.py`, with `cut-check.md`: when the context is cut, a fresh reader holds the talk since the last cut against what went into files, and lists what stands only in the talk. PreCompact starts it, SessionStart hands the list over.
- `words_check.py`, with `words-check.md`: a fresh reader holds a finished text against the curator's last five messages. As a Stop hook in the background, first with `--log`.
- `test_checks.sh`: both as hooks, with a made-up `claude`. It costs nothing and takes half a minute.
- `reminder_count.py`: what followed the reminder to re-read the curator's words.

## What the replay gave

**The cut check.** Four stretches of December in which somebody had looked for lost promises by hand, and eight cuts at which nobody had. A judge then searched the files of that moment and the six days after.

| | Things named | No file held it, and it came back later | No file held it, and nothing came after | Held or done already |
|---|---|---|---|---|
| Four stretches checked by hand | 30 | 17 | 10 | 3 |
| Eight other cuts | 29 | 12 | 11 | 6 |

- Of some 24 things that the hand checks had found missing, it named about half. As many again it named that they had not found, one of which a second hand check found an hour later.
- Sonnet and Opus were each asked at five of the twelve. Most of what the one named, the other named too. Sonnet costs 0.15 to 0.20 dollars at list price for a cut, Opus 0.34 to 0.44. Both take 20 to 30 seconds.
- One of the eight cuts gave ten things, because the boot note of that hour lay on the disk and not on `main`. The hook reads the disk.

**The words check.**

| Texts | Spoke |
|---|---|
| 60 with a known mistake against one of the last five messages | 17 |
| 60 without a known mistake, of the same length | 4 |
| 170 that answered the curator in December, drawn by chance, in two draws | 16 after the first draw's one fault of ours was mended |

By reading on in the talk, about half of the 16 are worth saying. It costs 2 cents a text and takes 3 to 5 seconds.

## What not to build

All by the same way of asking, at medium effort, the last at low.

| Check | With a known fault | Without | Why not |
|---|---|---|---|
| A worker's brief, before the launch, against the curator's last eight messages, older ones and the index | 10 of 50 | 3 of 50 | About four of the ten were the known fault. Some seven launches in a hundred have one at all |
| Statements against the results of the turn's calls | 17 of 29 | 15 of 30 | It finds something to say about every second text |
| Whether the text can be followed | 31 of 40 | 28 of 40 | The same |
| Signs that a script counts: codes, questions, sentence length | | | Only length tells anything, and mistakes for each thousand characters are level |

Why a search for the curator's older words brings so little: of 538 mistakes in a text for which a reader had named the earlier word, 155 went against the very last message, and 263 against one of the last five. Of the 275 older words, a search by the words of the text has 10 among its first eight finds.

## What is weak

- Readers, judges and keys are models, mostly the same one, and no person has checked them.
- "Nothing came after" can mean that nobody missed it, or that both forgot it.
- The words check saw only faults that somebody noticed. What it finds in the other texts was judged by one reading.
- Neither program has run in the live session. `cut_check.py` ran as a hook by hand, on the live transcript. That PreCompact comes before SessionStart, and that the added context arrives after a compaction, was tried in a small session on Claude Code 2.1.358.
- The cut check needs the conversation lens of the workbench to be up to date to the minute; `workbench.py` reads what is newer from the live transcript.
