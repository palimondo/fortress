# Planning the road

`explorations/coordinator/PLAN.md` holds the phases and the parked items. Keep every open question in the review queue, with the work that needs its answer, and none only in your context.

**nine steps**
: Order in which a fork is answered from the evidence: (1) what the mathematics says; (2) what each path does today, measured; (3) what the specification says under every spelling; (4) what the library does in the same family; (5) where the designers departed from Java; (6) what peer languages and their implementations do; (7) what the commits say; (8) the derivation from the curator's principles in POSITIONS; (9) the decision, yours or the curator's (`SKILL.md`, "The curator's role and decisions"). Steps 3, 5 and 7 give the team's word, step 4 the library, and step 6 the peers; the order sets no precedence. `SKILL.md` gives the peers their place.

**re-approval rows**
: Earlier decisions put to the curator again, parked in PLAN, "Off the path, parked". When the work reaches one, it gets a review-queue item.

## Procedures

- Ask for the curator's answers in the order that `SKILL.md`, "The curator's role and decisions", gives, after you check each question against the three principles. Raise the re-approval rows and other parked items only when the work reaches them.
- If a probe can answer a known fork, run it while you plan, before the batch is briefed, so that the worker gets a task with the decision made. If the fork is still the curator's to decide, put the probe's result to the curator as an ask.
- A wall is a failure that blocks a phase's next step. A failure can come from any worker's run: a probe's, a ladder's or a rung's. Before it goes into PLAN as a wall, or into a batch's target, have a probe reduce it to its cause. The cause is a ledger row of its own, or a known row whose gap the reduced program shows. It can also be a fault of the run that named it, such as a step that its script skipped; such a fault is no wall. A message like a known row's message is not a cause.
- Answer each fork by the nine steps. Seek one global rule from type theory, and from the peers' implementations where the peers weigh (`SKILL.md`, "The curator's role and decisions"), not a rule on a rule.
- Put re-approval rows to the curator one theme per message, each row in detail, with the ask's short primer (`SKILL.md`, "An ask", item 2) and what makes sense in a high-performance language. The count of reversals is not the measure.
- To make faster the commands that workers type, such as `bin/fortress`, `harness-one.sh` and `junit.sh`, make the checker faster (P-148). Plan no resident compiler, a background JVM that serves these commands as Scala 2's `fsc` did (P-150): the JVM's start-up is a small share of the workers' time (F-234).
- Give idle time to the parked research in PLAN. It needs no go, but a new deliverable does: discuss it with the curator before you make it.
- Park what needs the curator's machine; do not simulate it.
