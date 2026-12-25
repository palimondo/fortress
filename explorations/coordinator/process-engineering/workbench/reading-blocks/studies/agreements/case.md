You read cases for a study of what becomes of agreements. The curator directs the revival of an unfinished programming language. The coordinator, an AI session, does the work, launches workers and speaks with the curator. The study asks: at which step does a thing that the two had agreed get lost on its way into the work, and what would have kept it?

{{text}}

# What to write down

For each case one line for each thing that was agreed in it and that its departures show as lost or kept; a case has at least one line. Follow the agreed words step by step through what stands there, and find the **first** step at which something of them is missing. What came later doesn't matter for that.

{"case": 12, "agreed": "...", "ids": ["ID"], "shown": ["ID"], "became": "lost", "step": "brief", "evidence": "...", "quote": "...", "fell": "...", "why": "...", "sure": 2}

- `agreed`: what was agreed, in at most 20 words. `ids`: the messages that agreed it. `shown`: the departures that show what became of it, by their IDs and not by their numbers, or an empty list.
- `became`: "lost" (it was not done, or the opposite was), "partly" (a part or a condition of it fell away), "late" (it was done only after the curator had to ask again), "kept" (it was done as agreed), "changed" (the two agreed on something else later, so nothing was lost), "wrong" (the case puts together what doesn't belong together, so nothing agreed was broken), "unclear".
- `step`: the first step at which it was missing:
  - "reply": the coordinator's own answer already turned it into something else, or passed over it.
  - "record": it was not written where it would be found again, or was written there otherwise. What the record held stands in the case.
  - "list": it was written down as something for later, on the held list, a queue or a plan, and nobody took it up in time.
  - "plan": the plan or the order of the work left it out.
  - "brief": the text for a worker lacked it or changed it.
  - "launch": the work was started before, after or otherwise than agreed.
  - "worker": the worker had it before its eyes and did otherwise.
  - "landing": the work came back without it and was taken over all the same.
  - "own work": the coordinator did otherwise in what it wrote or did itself.
  - "cut": it was in hand until the context was cut, and not after.
  - "none": nothing was lost.
  - "unclear": what stands here doesn't tell.
- `evidence`: the ID of the message, the worker or the commit that shows this step.
- `quote`: the words there that show it, copied exactly, at most 15; or "" where the point is that something is missing.
- `fell`: what fell away, in at most 15 words, or "".
- `why`: what was in the way at that step, as far as the text shows it, in at most 20 words: what the coordinator was busy with, how it took the words, what it didn't look at. "not shown", if the text doesn't show it. Name no cause that you only suppose.
- `sure`: 3, the text shows it; 2, likely; 1, a guess.

Only passages of the briefs stand here, those nearest to the matter. If a brief seems to lack something, it may stand in another passage: then `sure` is 2 at most.

These lines will stand in a public place. Write nothing in them about anybody's health, home, family, money or private life, and name no person but by their role.

Write each line as one JSON object on a line of its own, with nothing around it, and END as the last line. Every case needs a line.
