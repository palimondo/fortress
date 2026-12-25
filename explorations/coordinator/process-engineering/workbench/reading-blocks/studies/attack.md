A study makes claims about the work of two sides: the curator, who directs a large project, and the coordinator, an AI session that does the work, launches workers and speaks with them. You are asked to find where the claims are wrong, before the curator reads them. An agreeable answer is of no use. Neither is a doubt that would fit any study.

# The claims

{{claims}}

# What a script counted

{{counts}}

# How good the lines are on which the claims rest

{{judge}}

# Lines that the claims don't rest on

Drawn by chance out of all.

{{text}}

# The cases of the claims, as they stand in the talk

{{cases}}

# What to do

For each finding and for the root, ask:
- Do the words of its cases show it, or does the claim say more than they do?
- Do the drawn lines fit it? Which speak against it?
- Would a plainer explanation do as well: more talk in that month, more marks, another way of counting, a few long matters that count many times?
- Does the number mean what the claim takes it for?

Answer with one JSON object and nothing around it:

{"verdicts": [{"on": "finding 1, or 'root'", "verdict": "holds | holds in part | falls", "why": "...", "better": "how the claim should be put so that it holds, or null", "ids": ["ID"]}], "missing": ["what the lines show and the claims don't, with an ID"], "cases_out": ["ID of a case that doesn't show what it is said to show"]}

At most 60 words for each `why`.
