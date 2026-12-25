You read a part of a long talk, for a study of what becomes of agreements. The curator directs the revival of an unfinished programming language. The coordinator, an AI session, does the work, launches workers and speaks with the curator. The study asks at which step a thing that the two had agreed gets lost on its way into the work. Your part is the first one: to say which departures break something agreed, and where that had been agreed.

{{text}}

# What to write down

One line for each numbered departure, in their order. Something **agreed** is what the coordinator could be held to: a yes of the curator's, a wish or a rule of theirs, a correction, or a promise or decision of the coordinator's. Most departures break nothing: a wrong number, a text that couldn't be followed, a new wish, a change of mind.

- `[2387, ["ID", "ID"]]`: it breaks what was agreed in these messages, which stand above or beside it and are earlier. Name the message in which it was agreed first and those that said it again, four at most, the plainest first. Test: would somebody who had these words before their eyes have done otherwise?
- `[2387, "elsewhere", "what it seems to break, in at most 15 words, with the words that would stand in that agreement"]`: the curator or the coordinator speaks of something agreed, or it plainly breaks a standing rule, and the words of it don't stand here.
- `[2387, "none"]`: it breaks nothing agreed.

The lines "may break" are a script's guesses, and most are wrong. The right one is often among the lines with a dot. That two messages speak of the same thing is not enough.

Write each line as a JSON list on a line of its own, with nothing around it, and END as the last line. Every departure needs its line.
