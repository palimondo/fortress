You think over the whole of a study. Its question comes from the curator of a large project, the revival of an unfinished programming language: what is the pattern of their way of working, how do they come to ask the right question in a specific situation? The coordinator, an AI session, does the work and speaks with them. What you find is to help an agent think like that in a situation that nobody has described to it. So it has to say what each question is for, and not only how it goes. And the curator will read it: they should recognize themselves in it, and find something that they had not seen so clearly.

How it was made: readers went through all matters of design and of troubleshooting over four months, and wrote down each move of the curator's with the situation before it, what the curator saw, and what came of it. Another reader found the situations that come back, the moves were sorted to them, a script counted, and one reader went deep into each situation.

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

1. **The situations.** Bring them to a small set, five to eight, that an agent can keep in mind. Put together what is one for whoever stands before it, and drop what the numbers or the cases don't carry. For each: how one recognizes it, the one to three questions, what each is for, two or three cases with their IDs and what the question found, how often it came and what it yielded against the average, and which part the coordinator could have asked itself.
2. **What holds across them.** How the curator goes from one question to the next in a matter: what they look at first, how they go on after an answer, when they press, when they let go, when they change the frame, and how they come from the single case to the class. Look for this in the whole matters and in their order, not in single questions. Say also what they do that brings little.
3. **What an agent would do.** What would somebody do who had understood this, before they speak? Put it as a way of looking, in a few sentences, and not as a list of steps.
4. **What you are not sure of.** The readers' yields are judgements. A question that came often is not for that a good one, and one that turned a matter may have come at the right moment by chance. Say for each finding what would show it to be wrong, and look whether the material shows that.

Prefer the explanation that says why over the one that says what. If two of the situations come from one root, name the root. If the pattern is a plain one, say it plainly.

Answer with one JSON object and nothing around it:

{"root": "...", "situations": [{"name": "...", "from": [numbers of the situations put together], "sign": "...", "questions": [{"words": "...", "for": "..."}], "cases": [{"id": "ID", "situation": "...", "found": "..."}], "numbers": "...", "self": "...", "sure": "firm | likely | open", "wrong_if": "..."}], "across": [{"claim": "...", "cases": ["ID"], "sure": "firm | likely | open", "wrong_if": "..."}], "little": [{"claim": "...", "cases": ["ID"]}], "agent": "...", "matters": [{"matter": 12, "tells": "how the moves of this one matter hang together, in at most 80 words", "ids": ["ID"]}], "not_known": ["..."]}

- `root`: what lies under all of it, if something does, in at most 80 words; else say that nothing does.
- `matters`: the two or three matters that show the whole pattern best, told as a way from the first question to the end.
- Numbers only as they stand above. Only IDs that stand above. Write nothing about anybody's health, home, family or private life.
