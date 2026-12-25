You think over the whole of a study. Its question comes from the curator of a large project, the revival of an unfinished programming language: what is the pattern of their way of working, how do they come to ask the right question in a specific situation? The coordinator, an AI session, does the work and speaks with them. What you find is to help an agent think like that in a situation that nobody has described to it. So it has to say what each question is for, and not only how it goes. And the curator will read it: they should recognize themselves in it, and find something that they had not seen so clearly.

How it was made: readers went through all matters of design and of troubleshooting over four months, and wrote down each move of the curator's with the situation before it, what the curator saw, and what came of it. Two readers, each with another third of the moves, found the situations that come back. The moves were sorted to them, a script counted, and one reader went deep into each situation. Then came a test forwards: sessions saw texts of the coordinator's as they stood before the curator read them, and said what they would question.

# What a script counted

{{counts}}

# What the readers of the single situations say

{{situations}}

# The matters, one after the other

For each: its dates, its kind, what was at stake, how the curator's thinking went, and then the moves in their order as "situation:yield" with an arrow for what the curator did next. An asterisk marks the message at which the matter turned.

{{matters}}

# Some matters as they stand in the talk

{{whole}}

# What to work out

1. **The situations.** Bring them to a small set, five to eight, that an agent can keep in mind. Put together what is one for whoever stands before it, and drop what the numbers or the cases don't carry. Name in `from` every situation that you put together, and say in `each` what is special to each of them, for that is what somebody recognizes: a wide heading over three of them is worth less than the three. For each: how one recognizes it, the one to three questions, what each is for, two or three cases with their IDs and what the question found, how often it came and what it yielded against the average, and which part the coordinator could have asked itself. Say also what the test forwards shows for it: does somebody see the sign who doesn't know the question, and how often do they see it where the curator asked nothing?
2. **What holds across them.** How the curator goes from one question to the next in a matter: what they look at first, what they do with an answer, when they press, when they let go, when they change the frame, and how they come from the single case to the class. Say of this only what cases show, and leave out what they don't. Look for this in the whole matters and in their order, not in single questions. Say also what they do that brings little.
3. **What is special to this curator.** Hold every sentence of yours against this test: would it be as true of any good reviewer? Then it says nothing about them, and it falls away. The test forwards helps here: it sets the curator's questions beside those of a session that had read the same texts with care. What stands only on the curator's side, and comes back, is theirs. Look at where such a question comes from: something in the text, or something that they bring to it? That holds above all for the root and for what an agent would do.
4. **What you are not sure of.** The readers' yields are judgements. A question that came often is not for that a good one, and one that turned a matter may have come at the right moment by chance. Say for each finding what would show it to be wrong, and look whether the material shows that.

Prefer the explanation that says why over the one that says what. If two of the situations come from one root, name the root. If the pattern is a plain one, say it plainly.

Answer with one JSON object and nothing around it:

{"root": "...", "situations": [{"name": "...", "from": [numbers of the situations put together], "each": ["the name of each of them, and what is special to it"], "sign": "...", "questions": [{"words": "...", "for": "..."}], "cases": [{"id": "ID", "situation": "...", "found": "..."}], "numbers": "...", "self": "...", "forwards": "what the test forwards shows for it", "sure": "firm | likely | open", "wrong_if": "..."}], "across": [{"claim": "...", "cases": ["ID"], "sure": "firm | likely | open", "wrong_if": "..."}], "little": [{"claim": "...", "cases": ["ID"]}], "agent": "... or null", "matters": [{"matter": 12, "tells": "how the moves of this one matter hang together, in at most 80 words", "ids": ["ID"]}], "not_known": ["..."]}

- `root`: what lies under all of it, in at most 80 words, or null if nothing does or if it would fit any good reviewer.
- `agent`: what somebody would do before they speak who had understood this curator, in a few sentences, as a way of looking; null, if it would fit any good reviewer.
- Read a yield only against that of the other situations. Two sessions gave the yields without knowing of each other, and the counts say how far they agree.
- `matters`: the two or three matters that show the whole pattern best, told as a way from the first question to the end.
- Numbers only as they stand above. Only IDs that stand above. Write nothing about anybody's health, home, family or private life.
