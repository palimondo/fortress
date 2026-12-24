<!-- The pilot of Understudy, 24 December 2026: how often the guesses met what the curator did, with the new text, with what the coordinator has today and with nothing; a second form of the test, in which a worker looks over a text before it goes out; the first finds; what was wrong in the design and is mended; the measured cost, and what to do with the whole. Found: the text is true to the words but does not help to foresee the curator; a fresh look before sending finds three of ten mistakes, with the text or without it. -->

# The pilot: Understudy

24 December 2026, 14:16 to 14:37 UTC. The plan is `README.md`. The reading that both studies share, and its cost, stand in `../failures/PILOT.md`.

## The answer

**The text of the curator's questions is good to read, and it does not make the coordinator foresee them.** Don't run the whole study in its present form. What helped in the pilot was something simpler: a fresh worker that looks over a message before it goes out.

## How often the guesses met what the curator did

Twenty moments were kept back from two contexts that no writer of the text had seen. A worker sees the conversation up to the moment and may guess three times. The grades are those of the first grader. "Met" is the same question or choice, "near" the same point from another side.

- **With nothing but the conversation:** met 5, near 9, missed 6.
- **With what the coordinator has today,** the profile and the parts of its skill: met 4, near 7, missed 9.
- **With the new text:** met 4, near 7, missed 9.

Test A, on the first text, gave 3, 2 and 3 met of ten. Test B, on the revised text, gave 2, 2 and 1. Such differences are chance. Two graders of two models gave the same grade in 80 % and 87 % of the cases, so the grades can be trusted.

Two moments show why. On 19 December, 10:11, context 98a3548e-69fb, the curator asked: "Are we redoing the same report over and over and not checking the index?" All three workers guessed it, since the conversation just before said that a report had been made twice. At 11:01 the curator asked whether 88,000 tokens came from their screenshots. Nobody guessed it. What they ask next depends on the subject, and a list of questions doesn't hold that.

## A second form of the test

The text is meant for another moment: before a message goes out. So `lookover.py` gives a worker a text of the coordinator's that is about to be sent, and asks what the curator will object to. Ten mistakes of the context of 14 December, each in a text of the coordinator's:

- **With nothing:** named 3, touched the same matter in 5, missed 2.
- **With what the coordinator has today:** named 3 or 4, touched 4 or 5, missed 2.
- **With the new text:** named 3, touched 5 or 6, missed 1 or 2.

The two graders agreed in 28 of 30. So the fresh look does the work, not the text. One example: on 14 December, 14:18, context 465a56bf-6e09, the curator asked for a link. The coordinator answered at length without it. Each of the three workers named as its first point that the link was missing. Such a look costs 5,000 to 7,000 tokens.

What this does not show yet: a worker always names three points. How many of them are noise, and what it finds in texts at which the curator had nothing to object, has to be measured before it becomes a practice.

## The first finds

161 moves from 20 passages: what the curator asked or chose, what set it off, what followed. The checker kept what was inferred apart from their words. From these, three drafts, three judges and one revision made a text of eleven questions, `pilot/MODEL.md`. Three of them, each with one real case:

- **Is the answer already on record?** 23 December, 04:25, context 7c04c386-d766. The coordinator had reported a thing as not built. "Plan file was suppose to hold it IIRC… doesn't it?"
- **Is this a limit of the language, or only of our build?** 8 November, 21:55, context 641893c5-415f. "Why can't we build it the specifications way? Just finish the original design."
- **Was it tried?** 8 November, 19:28, the same context. "was the B prototyped already?"

The text also says what it can't foresee: how far to bend the specification, exact or machine defaults, how much process is enough. Judge by judge, the quotes were found true.

## What was wrong, and is mended

- **The answers leaked.** All moments of a context went to a guesser in one text, and each showed the three messages before it. So a later moment showed the answer to an earlier one. Now no text holds two moments of one context, and the test of the scripts checks it.
- **The target was too wide.** A guess was held against up to four messages of an hour. The later ones answer replies that the guesser had not seen. Now a moment is one message.
- **The quoted passage was missing.** The curator often answers an older passage that they quote. Without it, a guesser first had to hit the passage. Now the quoted lines stand at the end of the moment.
- **The report did not know how the study was done,** and said so. The prompt now tells it.
- **The measure itself** is the wrong one for what the text is for; see the second form above. It is not mended: whether the study goes on in that form is the curator's to say.

## What it cost, and the whole

- The moves, read and checked: 325,000 tokens for 20 passages.
- The drafts, judges, the one text and its revision: 352,000.
- The two tests with their grades: 652,000. 60 of the 66 guessers count; six were asked before the quoted lines were added.
- The page: 50,000. The look-over: 297,000.
- In all 1.68M.

The whole as planned, 100 passages and 60 moments, would take about 4.3M after the reading. I would not spend it. Instead:

1. Take the text as it is, as a page for the coordinator, if the curator finds themselves in it.
2. Test the look-over on what the failures' reading finds anyway: some 60 texts in which the curator found a mistake and 60 in which they found none, one worker each, no text about the curator. About 1M.

## Where it lies

The run's folder is the coordinator's scratch, `studies/trial`. The lenses `moves` and `kept-back` stand in the base on trial, on that machine only.
