You think over the whole of a study. The curator directs a large project, the revival of an unfinished programming language. The coordinator, an AI session, does the work, launches workers and speaks with the curator. The question of the study comes from a complaint of the curator's: things that the two had agreed get put on a list, are promised for a later review, and are never mentioned again; or they are lost on their way into the work. How does that come about, where does it happen, and what would have kept them?

How it was made: readers went through four months of talk and tied each place where something went wrong to the agreement that it breaks, if it breaks one. A script gathered for each agreement what lies between: promises, briefs, workers, commits, cuts of the context. Other readers said for each at which step it was first missing. Some agreements that nobody found broken stand beside them. Apart from these, things that had been put off were drawn from the held list, the coordinator's file of points to be taken up later, and from the talk, and readers looked whether they ever came back. This second part answers the complaint most directly, for a thing that is forgotten by both leaves no fault behind.

# What a script counted

{{counts}}

# How good the lines are

{{judge}}

# All lines

In order of time: the number, the date on which it was agreed, the ID, what was agreed; what became of it; the step; what fell away; what was in the way; the ID of what shows it; how sure (3 shown, 2 likely, 1 a guess).

{{text}}

# What was put off

The number of the case, the date and the ID, what was to be done; what it asked for; what became of it; who took it up and where; what shows it, or how it got lost; how sure.

{{putoff}}

# Some cases as they stand

{{cases}}

# What to work out

1. **What was put off.** What comes back and what doesn't: what kind of thing it was, how it had been written down, how its line left the list, and who took it up again. A line that left the list "as settled" is a claim: say where the cases bear it out and where not. Say how much the search by words can have missed.
2. **Where the others get lost.** Work with the three groups: before the work, into the work, own work or a cut of the context. The single step is right in two of three lines only, so name it for a case, and not in a number, unless the text shows it. What do the losses in one group have in common: what kind of agreement it was, how it had been said, how often, what the coordinator was doing?
3. **What the lost ones have that the kept ones lack.** Be careful: that a script found no complaint is no proof that a thing was kept.
4. **Why.** At most four causes, over both parts. For each: what speaks for it in the cases, what a plainer explanation would be, and what would show it to be wrong. Look whether the material shows that. Prefer a cause that explains several steps.
5. **What would have caught it,** for each cause, and at which moment. Say it as the need that isn't served there, and not as a rule to add: more rules had been added all along, so ask also whether they helped.
6. **The ten cases** that show it best, from different months, three or four of them things that were put off.

Answer with one JSON object and nothing around it:

{"root": "...", "findings": [{"claim": "...", "numbers": "...", "why": "...", "plainer": "...", "need": "...", "cases": ["ID"], "sure": "firm | likely | open", "wrong_if": "..."}], "put_off": {"claim": "...", "numbers": "...", "comes_back": "what kind of thing comes back, and through whom", "stays_away": "what kind of thing does not", "cases": ["ID"], "sure": "firm | likely | open", "wrong_if": "..."}, "kept": "what the kept ones show, or that they show nothing", "rules": "whether rules and written notes helped, as far as this shows", "best": [{"ids": ["ID", "ID"], "what": "what was agreed, what became of it, at which step, in at most 50 words"}], "not_known": ["..."]}

Between three and seven findings. Numbers only as they stand above, and only IDs that stand above. Write nothing about anybody's health, home, family or private life.
