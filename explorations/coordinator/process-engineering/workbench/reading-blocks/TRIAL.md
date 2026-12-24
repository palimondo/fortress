<!-- The trial of the one reading, run on 2026-12-24, 15:24 to 15:30 UTC: which of the hand's points, ties, mistakes and decisions each reader found; what the readers marked that is no point; fifty-five disagreements read one by one; how alike they cut the episodes and name the kinds; one question against two; Haiku; what a part costs and what the whole would; what to change before the wide reading; how it was run; what it cannot show. Found: Sonnet at medium with one question for all tasks carries the reading. READING.md beside it is the design. -->

# The trial of the reading

## The answer

**One reader, Sonnet at medium, one question for all the tasks.** It clears every bar that was set but two: the kind of a decision, and the soft kinds. A part costs on average 38,000 tokens or 23 cents, the whole talk about 9.3 million tokens or 56 dollars.

**Opus at low is better by about nine points in a hundred,** for as many tokens and twice the price. That was measured on one stretch. Take it if the coordinator's own admissions and promises matter most.

**Two questions over the same text are not worth it.** They cost nearly three times as much and find what Opus finds in one.

## What each reader found

The marks: 170 points that stood before, called the hand's here, 97 of the curator's and 73 of the coordinator's; 86 ties; 31 known mistakes and 16 known decisions. I read the hand's points beside the readers' sentences myself and counted by meaning. No judge session was run.

**Sonnet, one question, three stretches**
- **The curator's points:** 91 of 97 whole, 4 in part, 2 missed. The two missed are the boot sign made of two pictures, and a pasted gauge of the context. The four in part all stand in long dictated messages: a reader took the frame of the wish and left out what it asks.
- **The coordinator's points:** 60 of 73 whole, 4 in part, 9 missed. Missed were two admissions, three promises, three requests to the curator and one idea, each deep in a long text. The bar was seven of ten.
- **Merged:** three hand points of one text stood in one sentence. Otherwise the reader divides finer than the hand.
- **Ties:** all 28 marked quotes, and 53 of 58 in the curator's own words. By distance: 52 of 56 to the text just before, 10 of 11 to the one before that, 19 of 19 to one further back.
- **Known mistakes:** 29 of 31 stand as a correction or as a tie that rejects or repeats. The other two have a point too, as a question and as an argument.
- **Known decisions:** 15 of 16 by their content, but only 10 by their kind or tie. The curator often decides with a question: "Shouldn't the skeptic pass be given guarding this?" So the study of deciding must start from proposals and questions too.

**All readers on the first stretch, 109 hand points**
- Sonnet, one question: 91 whole, 7 in part, 11 missed. Ties 23 of 26, own words 5 of 8.
- Sonnet, two questions: 99 whole, 4 in part, 6 missed. Ties 26 of 26.
- Opus at low, one question: 101 whole, 8 missed. Ties 26 of 26.
- Known mistakes, 14: all, 13 and 13.
- All three missed the same three: an idea, the promise of a report, and the request to read the first part of a report.

**What was marked that is none.** Hardly anything. Of Sonnet's 175 points on the first stretch 13 stand with no other reader, and one of these is empty ("Noted."). I read 30 more, drawn at random, beside the talk: all 30 sentences are true, one says little ("What am I missing?"). One sentence of an episode says the reverse of what the curator wanted, though the point beside it is right.

**Refused by the script at first:** 11 of about 730 lines.

## Who is right where they disagree

I read 55 disagreements.

- **Hand against reader, 15 ties.** The hand is right in 5. In 9 the reader's tie is right as well, mostly a second point of the message that goes to an older text; the hand gave each message one tie. One, "So what's next?", hangs on nothing.
- **Sonnet against Opus, 14 ties.** Sonnet is right in 4, Opus in 5, both in 5.
- **Kinds, 26.** In no case is the sentence wrong, only the label. The clearest pattern: a reproach in the form of a question. "How can it be misconstrued as that?!" is a question to Sonnet with one question, and a correction to the other two, who are right.

## How alike they are

- **Points:** 86 to 89 in 100 of Sonnet's stand with the others too.
- **Kinds:** the same in 87 of 100 common points. Single kinds: report 95, question, request and proposal 90, promise 88, correction and statement 86, decision 81, criterion 64, argument 56.
- **Ties:** the same in 78 of 100. More than half of the rest is one thing: one says "opens", the other "takes up". Of 156 pairs where one says "opens", both do in 72. So nothing may be built on "opens".
- **Subjects:** 83 of 100 share a word.
- **Episodes:** on the first stretch 16 of 18 cuts, compared pair by pair, lie within one message of a cut of the other reader. Chance would give a little under half. Three of the six cuts are at the same line with all three. The sentences tell the same story. The short stretch of the tries had only one in three, so the trial says yes for a part of some length and leaves short ones open.

## Haiku

At low it gave an answer for the first time, after it had thought twice up to the cap of 24,000. Claude Code's own switches for thinking changed nothing. It cost 111,000 tokens on the short stretch, where Sonnet needs 28,000. It has 92 points where Sonnet has 119, and calls half of its ties "opens". It is out.

One fault came to light there: when an answer is cut by the cap and goes on, `reader.py` gets only the last piece. The first half stood in the transcript.

## What it costs

At list price Sonnet costs 4 dollars a million tokens for new text and 10 for the answer, Opus twice that. This is reckoned from the calls of the pilots.

- **Sonnet, one question:** the three stretches took 51,000, 106,000 and 64,000 tokens, or 31, 59 and 42 cents. 27,000 of it was one second asking for six wrong lines.
- **Opus, one question,** first stretch: 53,000 tokens, 68 cents.
- **Sonnet, two questions,** first stretch: 147,000 tokens, 82 cents. The cache did not help, against what the plan said: the second question had 32,000 new tokens two minutes after the first. The cache holds only what is the same to the end of a message. In the same session, as a second turn, the text does come from the cache. And the reader that was asked for the coordinator's half gave the curator's 59 points all over again, which the script then threw away. Asking for half did not make the work half.

**The whole:** 247 parts, 4,871 messages of the curator's, 14.0 million characters. Scaled from the three stretches:
- Sonnet, one question: about 9.3 million tokens, 56 dollars.
- Opus at low, by the first stretch alone: about 9 million, 110 dollars.
- Sonnet, two questions, by the first stretch alone: about 24 million, 130 dollars.
- A session takes two minutes and 160 MB of memory. With 24 side by side the whole takes about twenty minutes.
- The three lenses would have about 11 MB.

## What to change before the wide reading

1. **The text between "opens" and "takes up".** Say that a further point of a message hangs on the same text as the first, unless its words lead elsewhere. "opens" is then only for a message that hangs on nothing.
2. **One line on reproaches:** a question that finds fault is a correction.
3. **Argument into statement.** The readers used it 1, 9 and 4 times and agree on half. Criterion stays, since the study of deciding needs it, with a sharper line against correction and statement.
4. **Long parts in two.** On the longest stretch the reader takes a third fewer points from the coordinator's texts in the last third than in the first. Known mistakes were not lost there. Cut parts of more than about 100,000 characters, with a few texts of overlap. This is a guess; try it on one part first.
5. **For the coordinator's texts:** name admissions, promises and requests to the curator once more at the end of the question. That is where the nine misses are.
6. **A second asking only for more than ten wrong lines.** It pays for the whole answer once more. Six cost 27,000 tokens.
7. **The cap:** collect all pieces of an answer from the transcript, or refuse one that hit the cap.

Changes 1 to 5 change the prompt. Try them on the first stretch, 51,000 tokens, before the rest is started.

## How it was run

**The stretches**
- 23 December, 03:19 to 07:56, the part 7c04c386-d766: 40 messages of the curator's, 86,000 characters; 109 points of the inventory, 26 ties, 14 mistakes, 5 decisions.
- 14 December, 10:33 to 19:53, the part 465a56bf-6e09: 76 messages, 146,000 characters; 60 ties, 17 mistakes, 11 decisions.
- 24 December, 10:45 to 13:29, the stretch e78661dc..29e56c0f: 56 messages, 100,000 characters; 61 checked points.

The keys lie outside the text that a reader gets: the inventory of 23 December, the remarks of the spirals where the coder was fairly sure of the tie, the pilots' key, and the check of the workbench's points.

**The sessions.** The first five ran side by side: Sonnet with one question on all three, Opus on the first, Haiku on the short stretch of the tries. I read Sonnet's first answer before the others were started. The two questions ran on the first stretch, and only the curator's half on the second: I stopped the other half when I saw that the limit of 600,000 would not hold.

**The tokens.** 605,000 are logged, 111,000 of them Haiku's. The stopped session had taken in about 52,000 more. So the trial went over its limit by nearly a tenth. The reasons: Haiku thought longer than reckoned, and the cache gave nothing.

**The runs** lie in `/tmp/claude-0/s/942566632896/scratchpad/reading-trial/runs/`, with the answers, the log and the small scripts that printed what I read. The lenses beside them are `points-one`, `points-split`, `points-opus`, `points-haiku`, and `ties-` and `episodes-` with the same endings. `python3 score.py ARGS.json` prints the counts again.

**The tries before it,** on 57 lines of this afternoon: Sonnet at medium twice gave the same points in 104 of 119, and low effort saved nothing. Haiku failed at medium and at high.

## What the trial cannot show

- **The 28 questions.** Their answers lie in other parts, and the topics are not made. They are the test after the first wide reading.
- **The ties over the borders of parts,** and with them the fate of an old promise.
- **Older talk.** All three stretches are from December. In August and September the coordinator was another model and wrote otherwise. Read one part of September before the wide reading starts.
- **Opus and the two questions on more than one stretch.** The nine in a hundred are ten hand points.
- **What all of them overlook.** The "hand" is no person's. The 109 points of the first stretch were taken from the chat by Sonnet too, for the inventory of 23 December, with other instructions. A point that both leave out shows nowhere here.
