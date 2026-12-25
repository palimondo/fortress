A study wants to know how the curator of a large project thinks when a design or a fault is on the table: in which situations they ask which question. The coordinator, an AI session, does the work and speaks with them. Readers have gone through four months of their talk and written down each move of the curator's: the situation just before it, what the curator seems to have seen in it, and what the move asks for in general terms. Here are all of them, in order of time. "?" stands behind what a reader inferred.

{{text}}

# What to find

Find the **situations** that come back, at most {{most}}. A situation is something that an agent can recognize in front of it, before anybody has asked: a state of the talk or of the work, such as something that was said without what it needs. It is not a topic, such as tests or numbers, and it is not the question itself. Two moves belong to one situation if the same thing in front of the curator made them ask, also where the words of the questions differ.

- Take the cut that explains why the question came just then. A situation that would fit half of all moves explains nothing, and one that fits five of them is a detail.
- The situations should not overlap much. Where two do, say in `apart` how to tell them apart.
- Don't force it. Moves that belong to none stay without one, and that is a result too.

Answer with one JSON object and nothing around it:

{"situations": [{"n": 1, "name": "...", "sign": "...", "question": "...", "for": "...", "apart": "...", "like": [numbers of six to ten moves that show it best, from different months]}]}

- `name`: the situation in at most 12 plain words, as a sentence or half of one, without a term that you coin.
- `sign`: how one recognizes it before anybody asks, in at most 40 words.
- `question`: what the curator asks there, in general form, one or two questions.
- `for`: what the question is for: what would go wrong without it, in at most 30 words.
- `apart`: how it differs from its nearest neighbour.
