<!-- Would the facts that the briefings lost on 8 October 2026 have prevented faults? Forty faults drawn at random from 203 that skeptics, gates, judges and reviews found in rungs of climb batches 11 to 45 whose worker got no finished patch, each held against FACTS as it stood at the batch's base. One would have been prevented, at most two; for 27 of them no fact came near. By a clone of the coordinator, 25 December 2026, 22:55 UTC. -->

# Would the facts have helped?

The curator asked at 22:43 UTC, once it was clear that the briefings had carried hardly any facts since 8 October: "is everything still functioning because of a miracle, or is it really proof that the facts are not needed, or we would be working so much better if the facts were in the whole time?"

**The answer: 1 of the 40 faults drawn would have been prevented by a fact on file that the worker did not get, at most 2.** That is 2.5 to 5 %, and with a sample this small it could be as high as about 17 %. Over the pool of 203 faults it means roughly 5 to 10, and hardly more than 35.

**What it does not answer:** whether the facts make better plans and decisions. It counts faults of the workers of single rungs, and only those that somebody found. What a fact quietly prevented does not show.

## How it was counted

- Climb batches 11 to 45 had 275 rungs. 80 got a patch or a probe's commit to apply, 6 more a prototype that was only described. 189 had none, and the sample comes from these: work that the workers did themselves.
- The faults are those of the change that a skeptic, a gather, a gate, a judge or a review found, by the section "Misses, by kind" of each batch's review. For climb batches 42c, 42d, 44b and 45 the skeptics' reports were read too. Climb batch 17 is missing, since its review has no such section. Left out: corrections of the record, defects that the tree had before, and what the workers caught themselves.
- That gave 203 faults, sorted by batch. Every fifth from a random start: 40 faults from 29 batches. About 23 are wrong behaviour, 13 missing or empty tests, 4 trims, comments or side effects. The draw: `scripts/faults-draw.py`.

## Held against FACTS at each batch's base

| | Faults |
|---|---|
| No fact said it or came near | 27 |
| A fact touched the subject but not the case | 9 |
| A fact said it | 4 |

**The four where a fact said it.** None of the four was in the worker's briefing.

- Climb batch 39b, rung N: 1/0 became infinity. F-339 says that the fold leaves a division by zero alone. The worker never opened F-339, but had read the same sentence in the skill.
- Climb batch 42c, rung W3, one of the two causes of that batch's red gate: a parameter type that was left out was read as `Any`. F-469 states the rule. The worker did not open it, but had read the rule in the skill and seen the code for it.
- Climb batch 44b, rung P: an operator over `()` was missed. F-561 names that place. The worker had printed it whole early on and still missed it.
- Climb batch 29, rung S: tests went on passing without testing anything. F-249 names one of the three. The worker never saw it. This is the one clear case, and it did no harm.

**The nine where a fact touched the subject.** In seven the worker had read a fact on the subject whole, and the fault came anyway. In two it never saw it: climb batch 42, rung L (F-281, which might have helped), and climb batch 42c, rung I (F-519).

## A second look, over all rungs without a patch since climb batch 14

| Batches | Faults a rung, no fact in the briefing | Faults a rung, one fact or more |
|---|---|---|
| 14 to 41 | 0.94 (36 rungs) | 0.81 (90 rungs) |
| 42 to 45 | 1.32 (22 rungs) | 1.29 (28 rungs) |

There is almost no difference. The two groups were not chosen at random, so this proves nothing alone.

## How sure this is

- One reader judged "would have prevented", a clone of the coordinator. Facts were looked for by words, so a few may be missed.
- What the worker had read was checked only for the 13 faults where a fact existed.
- A larger count would narrow the range, but 3 % or 15 % leads to the same conclusion.
