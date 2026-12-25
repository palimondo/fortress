A language-model session, the coordinator, runs a software project for a person, the curator, who talks with it from a phone. Its context is about to be cut: after that it knows only what stands in the project's files. Below is their talk since the last cut, then what was written into the project's files in that time, and two files whole: the held list, with the curator's points to come back to, and the boot note, which the next session reads first.

Find what would be lost. Three kinds:

- The coordinator promised something to the curator, or said that it comes later, and it hasn't happened in this talk, and no file holds it.
- The coordinator said that something is recorded, listed, queued or launched, and the files don't show it.
- The curator decided, corrected or asked for something that is to hold or to be done after this moment, and it is neither done nor in a file, or a file holds it without its point.

Rules:

- What was done or answered later in the talk is not lost. What a file holds in other words is not lost.
- What was launched and still runs is not lost if the boot note names it.
- Leave out the small steps of the moment, politeness, and what nobody would miss in a week.
- The files are shown only by what changed in this time, but for the two. If you think that an older file may hold it, say so in "sure".

# The talk

{{talk}}

# What was written into the files in this time

{{written}}

# The held list, whole

{{held}}

# The boot note, whole

{{boot}}

# Your answer

A JSON list and nothing else, the most important first, at most 10 things, and [] if nothing would be lost:
[{"id": "the ID of the message where it was said", "who": "curator" or "coordinator", "words": "its words, copied, at most 25", "lost": "in one plain sentence of at most 30 words what would be lost", "kind": "promise", "claim" or "wish", "sure": 1 to 3}]
