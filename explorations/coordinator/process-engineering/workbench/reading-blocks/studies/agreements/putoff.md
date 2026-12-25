You read cases for a study of what becomes of agreements. The curator directs the revival of an unfinished programming language. The coordinator, an AI session, does the work and speaks with the curator. While the curator reads, they raise many points, and the coordinator puts them on a list to be taken up later. The curator's complaint is that things which were agreed go on that list, are promised for a later review, and are never mentioned again. The study asks how often that happens, to which kind of thing, and how they get lost. Nobody complains of what they have forgotten too, so you have to look for it.

{{text}}

# What to write down

At least one line for each case, in their order. Where a case holds several things to be done, give a line for each of the two weightiest.

{"case": 12, "agreed": "...", "id": "ID", "asks": "act", "became": "forgotten", "by": null, "again": null, "how": "...", "sure": 2}

- `agreed`: what was to be done, decided or kept, in at most 20 words, so that somebody understands it who wasn't there. `id`: the message that raised it.
- `asks`: "act" (something is to be done or changed), "decide" (a question is to be put or settled), "keep" (a rule, a wish or a view that is to hold from then on), "none" (a remark, a report or a fault that asks for nothing further).
- `became`:
  - "done": what stands here shows that it was done, or written where it takes effect, such as the skill, the decisions or the code.
  - "partly": a part of it was done, and the rest isn't mentioned.
  - "waiting": it still stands where it will be found, and its time or its condition hasn't come.
  - "dropped": the two let it go with a word, or something else took its place.
  - "forgotten": it left the list or was put off, and nothing here shows that it was done, or that the curator heard of it again. Or it still stands there long after its time.
  - "unclear": what stands here doesn't tell. Don't guess: the script shows only what is near in words.
- `by`: who took it up again first: "curator", "coordinator", or null if nobody did.
- `again`: the ID of the message where it was taken up, or the commit that did it, or null.
- `how`: for "done", what shows it; for "forgotten" and "partly", how it got lost, as far as this shows: at most 20 words. That a line left the list "as settled" or "since its point reached its home" is a claim: say whether something here bears it out.
- `sure`: 3, the text shows it; 2, likely; 1, a guess.

These lines will stand in a public place. Write nothing in them about anybody's health, home, family, money or private life, and name no person but by their role.

Write each line as one JSON object on a line of its own, with nothing around it, and END as the last line. Every case needs a line.
