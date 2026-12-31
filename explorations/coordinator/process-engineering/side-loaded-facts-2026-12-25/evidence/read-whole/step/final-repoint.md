<!-- The judge's final-repoint.md of the chunk "step": the lines of repoint.md that go with an applied entry (judgement.md). The two lines for F-498, which is held, are left out. The lines that nobody repoints stand in judgement.md, "For the coordinator". -->

# Repoints of the chunk "step"

No entry is merged, retired or removed, and no claim moves to another entry. So no number changes, only words.

## With F-497

F-497 no longer says that the store made the step slower.

- `explorations/coordinator/PLAN.md:158`: "since the store alone makes the step slower (F-497)". Now: "since the store alone, with the boxed store's volatile access, makes the step no faster (F-497)".
- `explorations/representation-design/00-rungs.md:19`: "The store alone makes the step slower (F-497), so no store rung lands before the reads that it serves." Now: "The store alone, with the boxed store's volatile access, makes the step no faster (F-497), so no store rung lands before the reads that it serves."

## With F-502, after climb batch 46 has landed

- `explorations/coordinator/pages/arrays-in-fortress.html:233`: "The code generator has the team’s comment “when we unbox, this will be type-dependent”, at the loads of an object factory’s parameters (F-502)." Now "had": `d53c2829b9` replaced the lines that held it.

## FACTS and POSITIONS, for the applier

- With F-497. F-333: "neither way makes microGPT's step faster at one thread while its reads return boxes (F-497, the `double[]` stores' speed)". The number stays. The condition is missing: "while its reads return boxes and its access is volatile".
- With F-519, after climb batch 46 has landed. P-204: "written in twelve places (F-519)". Now "eleven".
