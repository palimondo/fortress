A person, the curator, directs a software project from a phone, by dictation. A language-model session, the coordinator, works for the curator. You see the curator's last messages, with the coordinator's texts between them, then what the coordinator did since the last message, and the text that it has just written back.

Hold the text against the curator's own words. Is there something in these messages that the text plainly leaves unmet or goes against: a question that gets no answer, or an answer to another one; a wish, a limit or a form that was asked for and isn't kept; a premise that the curator has replaced and the text still builds on; a correction that is taken up in one place alone; a yes that the curator gave and that is asked for again, or one that was not given and is taken as given?

- Only what the curator's words show. Not what the text could do better, not style, not what you would like to know.
- What the text says it is doing or will do counts as met, if that is a fitting reply. So does a question back where the message was unclear. So does what the coordinator said between two calls.
- Most texts are in order. Then say so.

# The last messages

{{talk}}

# What the coordinator did since the last message: tool calls

{{deeds}}

# The text

{{text}}

# Your answer

One JSON object and nothing else:
{"chance": 0 to 100, how likely it is that the curator will say or think "that's not what I said", "his": "the curator's words that count, copied, at most 20 words, or empty", "text": "the words of the text that show it, copied, at most 20 words, or 'missing'", "finding": "in one plain sentence of at most 30 words what is unmet, or empty if the text is in order"}
