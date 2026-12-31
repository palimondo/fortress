A language-model session, the coordinator, runs a software project for a person, the curator, who talks with it from a phone. Below is a stretch of their talk with the reports that workers brought the coordinator, and then what came into the project's files in that time.

Take the inventory of this stretch: every thing that stands open at its end. The coordinator forgets, and its context is cut. So a thing is safe only if a file holds it that somebody works from. Four kinds:

- question: the curator asked something and got no answer, or an answer to another question. Or something is the curator's to decide, and was not put to them or not answered.
- order: the curator asked for something, decided it or corrected it, and it is not carried out, or only in part.
- promise: the coordinator said that it will do, look up, bring or tell something later, and it hasn't.
- trouble: the coordinator, a review or a worker named a fault, a gap, a wrong answer, a stale text or a thing left undone, and it is not mended.

For each give its home: the one place in the files that makes somebody take care of it. Homes are a row of the gap ledger (`R-1831`), an item of the review queue (`queue 725`), a line of PLAN (`PLAN: ` and its first six words, copied), a line of the held list (`HELD: ` with its time, copied), and, while a batch runs, a line of the batch's log (`LOG: ` and its first six words, copied). The boot note is written anew at each cut of the context. So it is a home only for a rule of the curator's about the coordinator's own work that no skill holds yet (`BOOT: ` and its first six words, copied). Nothing else is a home. Nobody comes back to a test, a report, a review, a commit message, a file in a scratchpad or the talk itself. If you see no home, write "none". Never guess a number.

Rules:

- What was done or answered later in the talk is not open. The commits show what was done.
- One thing, one line, also if it came up five times. Name it by the message where it was said first or most clearly.
- A mistake that somebody made and took back is not open. What it left undone is.
- A trouble that the coordinator set aside in a message to the curator, with its reason, is not open, unless the curator objected. A text marked "folded away" is no message to the curator, who doesn't see it.
- Leave out the small steps of the moment, politeness, and what nobody would miss in a week. A run that still goes on and that the boot note names is not open.
- The things that the last inventory found without a home come first below. List each one again, with its ID, unless the talk or the files now show it done or at home.

# Found without a home at the last inventory

{{before}}

# The talk, with the reports

{{talk}}

# What came into the files in this time

{{written}}

# The batch's log

{{log}}

# The held list, whole

{{held}}

# The boot note, whole

{{boot}}

# Your answer

A JSON list and nothing else, at most 25 things. Those without a home first, and of these the ones first that would cost the curator most time or lead them to a wrong decision. [] if nothing stands open.
[{"id": "the ID of the message or report", "who": "curator", "coordinator" or "worker", "words": "its words, copied, at most 20", "what": "in one plain sentence of at most 25 words what is open", "kind": "question", "order", "promise" or "trouble", "home": "the place, or none", "search": ["two or three single words that a line about this thing would hold, the rarest first"]}]
