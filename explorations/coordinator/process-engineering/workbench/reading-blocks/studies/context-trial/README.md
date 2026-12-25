<!-- The trial of context, 25 December 2026: does a fresh reader who gets pieces of the past beside a text of the coordinator's ask what the curator would ask? What each program does, how to repeat it, what is weak. The results are in a report that is private for now. -->

# The trial of context

The study of the way of working showed fresh sessions the coordinator's texts alone. This trial puts beside each text what a script can find in the past, as of that moment, and asks the same question again. It is to tell which hooks are worth building.

**piece**
: What one rule brings, three or four short items: the curator's own words on the matter, the order behind the work, earlier promises, earlier faults, earlier delays, the record, the work since the last message, names that the curator never used.

**arm**
: One way of asking, over the same texts: `base` without pieces, `past` with them, `only`, where the reader may speak only from a piece, `only-other` with the pieces of another text.

## The programs

- `pieces.py ID`: the pieces for a text. A sign in the text's words decides which rule runs. Nothing later than the text is read: marks count only up to 38,000 characters of talk before it, since the readers mark a stretch of that length at once, and the record is the one at main's commit of that moment.
- `test_pieces.py OUT SET`: takes everything out that came after a text, and makes its pieces anew. They have to stay the same.
- `trial.py`: the texts, the sessions, the judges. Its head has the steps in order.
- `counts.py OUT SET ARMS`: the numbers.
- `past_check.py`: the smallest hook that could follow, to try by hand or with `--log`. It is registered nowhere.
- `reader.md`, `only.md`: the questions to the readers. `same.md`, `ground.md`, `sound.md`, `later.md`: the questions to the judges. `second.md`: does a remark still stand, when the talk is searched again with its own words?

## How to repeat it

    O=/some/folder/outside/the/repository
    python3 trial.py sets $O;  python3 trial.py bring $O test
    python3 trial.py ask $O test base,past,only --limit 20;  python3 trial.py ask $O test only-other --part 1/2
    python3 trial.py judge $O test base,past,only,only-other 1;  the same with 2
    python3 trial.py ground $O test 1;  python3 trial.py sound $O test past,only,only-other 1;  python3 trial.py later $O test base,only 1
    python3 trial.py second $O test 1        the remarks that the hook would make, and which of them still stand
    python3 counts.py $O test base,past,only,only-other

It needs the folder of the study before (`STUDY`), whose moves are the keys. OUT holds the talk itself, so it stays outside. A session costs 2 to 3 cents at list price, and all of it cost 28 dollars.

## What is weak

- A rule finds by words, and not by meaning. It adds pairs of words and the marks' topics, no more.
- The reader sees the last five texts of the talk, and not what the coordinator had in its context.
- Readers and judges are the same model. A judge sees no arm, but knows the curator's question where that is what it judges.
- The hook's settings, four kinds of pieces and a chance of 50, were chosen on the texts of the set `test`. The set `fresh` was read before that, but played no part in the choice.
- Links are cut from the texts, as in the study before. One question of a reader's was wrong for that.
