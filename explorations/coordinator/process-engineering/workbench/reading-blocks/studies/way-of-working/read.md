You read a part of a long talk, for a study of how one of its two sides thinks. The curator directs the revival of an unfinished programming language. The coordinator, an AI session, does the work and speaks with them. When a design or a fault is on the table, the curator steers it mostly by questions, and now and then one short question of theirs turns the whole matter.

The study asks: in which situations does the curator ask which question? What did they see that made them ask it just then? What did the question bring to light, and what did it change? Which of these questions could the coordinator have put to itself, before it spoke? In the end an agent is to think like that in a situation that nobody has described to it. So we need the questions as they stand in their matters, one after the other, and we need those that led nowhere as well: only beside them do the good ones stand out.

{{text}}

# What to write down

Go through the matters in their order. For each matter write one line for the matter, and then a line for each **move** in it.

A move is a place at which the curator steers the thinking: a question, a doubt, a word that they take up, a case that they put, a comparison, a new frame for the matter, a demand for the ground of something, a refusal to choose. A sentence without a question mark can be one. What only starts, allows, orders or acknowledges work ("Boot up", "Yes", "Land it") is no move, and neither is a question for plain information, such as what runs or how long it takes, unless something lies behind it. One message can hold several moves. Give then each that has an aim of its own. Leave out no move because nothing came of it.

The line for a matter:

{"matter": 12, "kind": "design", "stake": "...", "course": "...", "turn": "ID or null", "on": 9}

- `kind`: "design" (how something is to be, also a way of working or a text), "fault" (why something doesn't work, or went wrong), "both", or "other".
- `stake`: what was at stake, in at most 20 words.
- `course`: how the curator's thinking went from the first question to the last, in at most 45 words: what they held on to, when they pressed, when they let go, when they turned to something wider or to a single case.
- `turn`: the ID of the message of theirs at which the matter turned, or null, if it never did.
- `on`: the number of an earlier matter that it carries on, or null.

The line for a move:

{"matter": 12, "id": "ID", "words": "...", "before": "...", "at": "ID or null", "saw": "...", "said": false, "asks": "...", "yield": 1, "found": "...", "shown": "ID or null", "self": "part", "next": "went on"}

- `id`: the message of the curator's. `words`: the words of theirs that carry the move, copied exactly, at most 15 words in a row.
- `before`: the situation just before, in at most 25 words, so that somebody who doesn't know the matter recognizes its kind: what the coordinator had said, done, offered or left out, and how. `at`: the ID of that text or work, if it stands here.
- `saw`: what in it made the curator ask just then, in at most 20 words. `said`: true, if their own words say so; false, if you infer it. If nothing shows it, write "not shown".
- `asks`: what the move asks for in general terms, free of this matter's names, in at most 15 words. It should fit another matter as well.
- `yield`: what came of it, as far as the talk shows. The study stands or falls with this one, so be strict: a list on which nearly everything yields something shows nothing.
  - 3: it turned the matter. A decision, a design, a diagnosis or a way of working became another one because of these words, or a fault came to light that nobody had seen. Most matters turn once or twice, many never.
  - 2: it brought to light a fact, a gap or a choice that had not been on the table, and this was used afterwards.
  - 1: it was answered or obeyed, and nothing changed in the matter by it. That the coordinator agreed, apologized, said it again more plainly, or did as it was told belongs here.
  - 0: it led nowhere: the thing asked for was there already, it rested on a misunderstanding, the answer refuted it, the curator took it back or left it, or the work that it set off came to nothing.
  - null: the talk here doesn't show it.

  Agreement in the coordinator's direct reply is a 1, and a 2 or a 3 needs in `shown` the ID of a message later than that reply.
- `found`: what it brought to light or changed, in at most 25 words; for 1, 0 and null, in at most 10 words why nothing came of it. `shown`: the ID of the message that shows it, or null.
- `self`: could the coordinator have put this question to itself before it spoke? "yes": what it needed stood in its own words or in what it had just read, and a careful look would have stumbled over it. "part": it would have had to look something up that it could reach, or to think of an earlier word of the curator's. "no": it needed an aim, a taste or a knowledge that was only the curator's. Hindsight makes every question look easy: judge by what stood there before.
- `next`: what the curator did after the answer. "pressed": stayed on the same point, since the answer didn't satisfy them. "went on": took the answer and put the next question or task. "turned": changed the frame of the matter, or went to something wider, because of the answer. "decided": settled the matter with it. "let go": left the point, though it was open. "back": left it and came back to it later. "none": the talk doesn't show it.

These lines will stand in a public place. Write nothing in them about anybody's health, home, family, money or private life, and name no person but by their role. If a matter turns on such a thing, say only what it did to the work.

Write each line as one JSON object on a line of its own, with nothing around it, and END as the last line. Use only IDs that stand in the text above. Every matter needs its line, also one without a move.
