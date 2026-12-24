<!-- The trial of the one reading, 2026-12-24, ready to be run: what two tries on one stretch showed; the stretches and the marks that exist for them; the readers, the steps with their commands and the tokens; what each block must reach; how a reader with many tasks is compared with one that has fewer; what the whole talk would cost; what the trial cannot show. READING.md beside it is the design. -->

# The trial of the reading

## What the tries showed

One stretch of this afternoon, 57 lines with 19 messages of the curator's, 34,000 characters.

- **Sonnet at medium** gave 119 points, their ties and three episodes. Not one line was refused. It took a minute and a quarter, 14,800 tokens of text and 12,800 of answer.
- **Sonnet at low** wrote as much, 12,950 tokens, so low effort saves nothing here. The trial leaves it out.
- **The two agree.** 104 of the 119 points stand in both. Of these, 97 have the same kind, 93 the same tie, 95 lead to the same record, and 98 share a word of the subject. The cuts of the episodes agree less: one of two or three.
- **Haiku failed, at medium and at high.** It thought until the cap, 128,000 tokens over a text of 14,000, and gave half an answer. Claude Code does not let one switch its thinking off. At high it was stopped after nine minutes without an answer. The two tries cost about 450,000 tokens, though only some 15 cents.

An agreement of two readers of one model says that the question is clear. It does not say that they are right. That is what the marks are for.

## The stretches and their marks

**1. The morning of 23 December, 03:19 to 07:56,** the part 7c04c386-d766. 40 messages of the curator's, 86,000 characters. It has three keys at once: 46 points of the curator's and 63 of the coordinator's from the inventory, 26 ties made by hand, 14 mistakes and 5 decisions of the pilots' key.

**2. 14 December, 10:33 to 19:53,** the part 465a56bf-6e09. 76 messages, 147,000 characters, longer than nine of ten parts. 60 ties by hand, 17 mistakes, 11 decisions.

**3. Today, 10:45 to 13:29,** the stretch e78661dc..29e56c0f. 56 messages, 100,000 characters. 61 points of the check of the workbench's points, each with the ID of its message, and what became of each. It is the key for promises and open points.

The remarks of the spirals count where the coder was fairly sure of the tie. The keys lie outside the text that a reader gets.

## The readers

- **one:** Sonnet at medium, all tasks in one question. All three stretches.
- **split:** Sonnet at medium, two questions over the same text: first the curator's points, then the coordinator's and the episodes. Stretches 1 and 2.
- **opus:** Opus at low, all in one question, stretch 1. In the pilots it missed the fewest mistakes.
- **haiku:** Haiku at low, first on the short stretch of the tries. If it answers there, on stretch 1.

There is also a reader with fewer tasks that costs nothing: the pilots' readers read stretches 1 and 2 with a narrow question. They found 46 of the 48 known mistakes of five parts (Sonnet at medium), and all 48 (Opus at low).

## The steps

Each command goes on where it was stopped. All run with `nice -n 19`, three sessions at once.

1. `python3 quotes.py --write`. The lens of quotes, by a script.
2. `python3 reader.py trial-haiku.json`, then `python3 score.py trial-haiku.json`. Its cap is 10,000 tokens an answer, but Claude Code starts again after a cap, so it can cost up to about 90,000. If there is no answer, or half of one, Haiku is out: do not try it again.
3. `python3 reader.py trial.json`. The question of `split` comes after that of `one`, so it reads the text from the cache.
4. `python3 score.py trial.json --judge`. One session for each stretch says which of the hand's points a reader has by their meaning. Read twenty of its answers yourself.
5. Read ten refused lines (`OUT/faults.jsonl`), twenty points and ten far ties of each reader beside the talk.

**The tokens:** `one` about 260,000, `split` about 110,000, `opus` about 60,000, the judge about 40,000, Haiku up to 90,000. Together 560,000 at most. `trial.json` starts no new session once 500,000 are spent. Haiku's part on stretch 1 comes only if there is room.

## What each block must reach

**Points.** Four of five hand points of the curator's found by their meaning, and seven of ten of the coordinator's. At most 3 lines in 100 refused at first. In the last third of the long stretch no more missing than in the first.

**Kinds.** Two readers give the same point the same kind in four of five cases. If two kinds are exchanged in more than one of three cases, they become one. Watch criterion, argument and statement, which are the soft ones.

**Ties.** Nineteen of twenty marked quotes lead to the right record. In the curator's own words, 17 of 20 where the text lies next or one back, and three of four where it lies two or more back. There are only 19 far ones in the keys, so one more or less is five in a hundred: read each miss.

**Known mistakes.** 28 of the 31 stand as a correction, or as a tie that rejects or repeats. **Known decisions:** 14 of 16.

**Episodes.** At least half the cuts of one reader lie within one message of a cut of the other. If not, the talk may have no such cuts: then the episodes are made afterwards by a script, from runs of points with one subject, and a cheap model writes the four sentences.

**Subjects.** Four of five common points share a word of the subject. More cannot be said before the topics are made.

A block that falls short is changed and tried again on one stretch. If the ties fall short only where the source lies before the part, that is for the step over the borders and no fault of the reader.

## Many tasks or fewer

`one` and `split` are the same model at the same effort over the same text, held against the same keys, so the only difference is the number of tasks in a question. Splitting costs a second answer's thinking, about a fifth more tokens on the whole.

Split if it finds clearly more: three more of the 31 mistakes, or ten in a hundred more of the hand points, or of the ties in the curator's own words. With less, one question stays. The pilots' narrow readers tell the same from the other side: if `one` loses mistakes that they found, look whether the message has no point at all or only another kind. The second is no loss.

## What the whole talk would cost

It is more than we have said so far. 247 parts hold a message of the curator's, 14.0 million characters with the descriptions of the work. That is about 5.5 million tokens of text. The answers come on top: by the tries, between 3 and 5 million tokens, since 60 of 100 points are the coordinator's. Together 9 to 11 million tokens, with Sonnet some 40 to 65 dollars at list price. We had counted with 5 million, for the reading alone. After the trial, reckon again from `log.tsv`.

What would make it cheaper, in this order:
1. Fewer points of the coordinator's: leave out statements, and tie the text that answers a question without a point.
2. No sentence for the coordinator's points, since its words are clear without mending.
3. Haiku, at a twentieth of the price, if it answers.

## What the trial cannot show

- **The 28 questions.** Their answers lie in other parts, and the topics are not made. They are the test after the first wide reading: does a way through topics and episodes lead to the place where the answer stands, more often than a search for words?
- **The ties over the borders of parts,** and with them the fate of an old promise.
- **Older talk.** All three stretches are from December. In August and September the coordinator was another model and wrote otherwise. Read one part of September before the wide reading starts.
