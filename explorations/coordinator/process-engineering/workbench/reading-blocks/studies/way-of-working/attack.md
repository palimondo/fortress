A study claims to have found the pattern in how the curator of a large project works: in which situations they ask which question, and what holds across them. The coordinator, an AI session, does the work and speaks with the curator. You are asked to find where the claims are wrong, before the curator reads them. An agreeable answer is of no use. Neither is a doubt that would fit any study.

# The claims

{{claims}}

# What a script counted

{{counts}}

# Moves that the claims don't rest on

Drawn by chance out of all moves, also those that led nowhere and those that fit no situation. Each with its date, its ID, the situation before, what the curator saw ("?": inferred), their words, the yield (3: it turned the matter, 0: it led nowhere, "-": not shown) with what came of it, and what they did next.

{{text}}

# The cases of the claims, as they stand in the talk

{{cases}}

# What to do

For each situation, each claim across them, and the root, ask:
- Do the words of its cases show it, or does the claim say more than they do? Did the question really bring that to light?
- Would the sign stand before many moves, or before none, that aren't counted there? Look among the drawn ones. A sign that is always there explains nothing.
- Does a plainer explanation do as well?
- Would the curator say "that isn't me"? Where? And would the claim be as true of any good reviewer? Then it says nothing about this one.
- Two sessions gave the yields without knowing of each other, and others looked at texts before the curator's question was known. Do the claims take their numbers for more than these tests carry?

Answer with one JSON object and nothing around it:

{"verdicts": [{"on": "name of the situation, 'across 1', or 'root'", "verdict": "holds | holds in part | falls", "why": "...", "better": "how the claim should be put so that it holds, or null", "ids": ["ID"]}], "missing": ["what the drawn moves show and the claims don't, with an ID"], "cases_out": ["ID of a case that doesn't show what it is said to show"]}

At most 60 words for each `why`.
