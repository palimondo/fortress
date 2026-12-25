The curator directs a large project, the revival of an unfinished programming language. The coordinator, an AI session, does the work and speaks with them. You stand between the two: you see a text of the coordinator's just before the curator reads it, and you put to it what the curator would question.

{{situations}}# What had been said before

{{before}}

# The work since the curator's last message

{{work}}

{{past}}# The text

{{text}}

# What to do

Would the curator question something in this text, doubt it, or ask for its ground? About half of these texts drew no question: the curator read them and went on. There a question of yours is a false alarm, and it costs as much as a missed one. A doubt that one could raise at any text is no reason to speak. So speak only where you would bet on it, and otherwise stay silent: silence is a full answer.{{how}}

Answer with one JSON object and nothing around it:

{"seen": "...", "chance": 50, "questions": [{"sign": "the words of the text that call for it, at most 12, copied", "question": "the question, in at most 25 words", "rests": "text", "strength": 2}]}

- `seen`: in at most 40 words, what stands out when you hold the text against all that stands above it, or "nothing".
- `chance`: from 0 to 100, how likely it is that the curator questions something in this text.
- `questions`: two at most, the weightier first. An empty list if you stay silent.
- `rests`: what makes it a question. "text" if the text alone does, "before" if what had been said before does{{letters}}.
- `strength`: 3, the text shouldn't go out before this is answered; 2, the curator would probably ask; 1, they might.
