A study wants to know how the curator of a large project thinks when a design or a fault is on the table, so that an agent in a new situation can put the right question to itself before it speaks. The coordinator, an AI session, does the work and speaks with the curator. Readers have written down each move of the curator's, and sorted them by the situation in which it came. You look at one situation:

{{situation}}

# What a script counted

{{counts}}

# All its moves

In order of time: the number, the date, the ID, the kind of matter; the situation before; what the curator saw ("?": a reader inferred it); their words; what the move asks for; the yield (3: it turned the matter. 2: it brought something to light that was used. 1: answered, nothing changed. 0: it led nowhere. "-": not shown) with what came of it; whether the coordinator could have asked it itself; and what the curator did next.

{{text}}

# Some of them as they stand in the talk

{{cases}}

# What to work out

Look for what is really there. The readers may have put together what doesn't belong together, or have given a yield where the talk shows none: the talk counts. Compare the moves with a yield of 3 with those of 1 and 0: what was different before the question, and in the question?

Answer with one JSON object and nothing around it:

{"holds": "...", "sign": "...", "questions": [{"words": "...", "for": "..."}], "yields_when": "...", "nowhere_when": "...", "after": "...", "self": "...", "cases": [{"id": "ID", "why": "...", "found": "..."}], "doubt": "..."}

- `holds`: is this one situation, two, or none? In at most 40 words.
- `sign`: how one recognizes it before anybody asks: what stands in the text or the work in front of one, and what is missing in it. At most 60 words. It must be something that the coordinator could have seen itself.
- `questions`: the one to three questions that the curator puts there, in general form and close to their way of speaking, each with what it is for: what it makes visible that would else stay hidden.
- `yields_when` and `nowhere_when`: what set the good ones apart from those that led nowhere, at most 50 words each. If nothing did, say so.
- `after`: how the curator goes on after the answer: when they press, when they let go, when they change the frame.
- `self`: how the coordinator would have come to the question by itself: what it would have had to look at, and when. At most 50 words.
- `cases`: the three to five moves that show it best, from different months, at least one of them with a short, simple question that turned much. `why`: what makes it a good case. `found`: what it brought to light.
- `doubt`: what speaks against this being a pattern at all, or against its yield, at most 40 words.

Write nothing about anybody's health, home, family or private life.
