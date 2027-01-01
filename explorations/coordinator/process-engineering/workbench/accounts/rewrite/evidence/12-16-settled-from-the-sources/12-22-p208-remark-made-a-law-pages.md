# 22 December: the curator's remark on special cases for the library's numbers, and the entry P-208

## The days, from the sources

**What brought it up.** The curator was reading a page on the checker and had just found that `n = 7` was handled wrongly. At 12:04 UTC they added a second thought (`45411327-df03`): the checker seems to hold special code for the library's number types. Fortress is a small language, and what the library can define, a user's types should be able to define too. "How would we plug in users ZZ128 in theory into this? Like that path must be open." Some things are necessary for the JVM, but the flexible core should have no "special cases and hacks". They asked for one thing: a probe that counts the special cases.

**How it went on.** The coordinator launched the probe (worker `a17503bcce724c3df`). Its brief also ordered, "in the first minutes", that the remark be recorded as a decision of the curator's. So P-208 stood in POSITIONS at 12:06 (`35f4f8fd41`), before the curator had seen a text. It had three forms in 20 minutes:

1. 12:06, a law: the compiler "holds no special case that favours a library type", except for the JVM.
2. 12:14, an aim. The curator had written "You start to sound dogmatic where I meant to be pragmatic" (`46e7c147-3d19`). The coordinator softened the entry to "an aim to weigh by, not a ban" and added a test of cost (`63d0ee481a`, shown at 12:19 in `256b49f7-85cb`).
3. 12:25, a law again. The curator had said "P208 isn't what I meant. Copy yourself and reason from context" (`adef5921-7890`). A copy of the coordinator (`afd1bbcb104931946`) reread only that day's words, and called the softening the mistake (`db155644-a253`, `65121e6890`).

The probe came back at 12:51 (`2386f2fb-ea51`). It found 47 places: 20 necessary, 15 special cases in the core or the library, 12 leftovers. Most of the 15 are the revival's own. A user's `ZZ128` passed 45 of 76 checks. The review sorted the places by P-208's line, and two new questions got their defaults from it: 710 (open `AnyIntegral`) and 711 (a computed constant such as `3 + 4` is a numeral at every type). Both would have reversed decisions of the curator's, P-44 and P-174.

At 15:38 the curator refused to sign (`ff40d4cb-07f5`). The third text was "even harder or more dogmatic". The coordinator was "reasoning from partial context": `AnyIntegral` is closed for a reason that has to do with arrays, the specification itself has `ZZ128`, the representation work is what blocks it, `CC64` is already the test of a user's own type, and other entries probably cover the point. They also asked the coordinator not to "turn around 100% and just retract it", but to get the context and argue: "I need you to be a partner in the design discussion."

A scout for the old talk and a reader of the design record went out (`a40188ff7753ac0cf`, `abd5750ce1956f3b9`). The curator had to point out that reports in the index already covered the second job; the coordinator had not searched it (`5392b24c-9675`, `9601bfa4-2679`).

**What came of it.** At 15:49 the coordinator gave a reasoned position (`6a65a906-4d9b`):
- P-208 goes. P-160, P-190 and P-192 hold most of it, and as a law it would overrule P-44 and part of P-174 without naming them.
- `ZZ128` was the wrong example, since the specification lists it. It waits for values of several JVM fields. `AnyIntegral` was closed on 19 September for the operators between an array and a number. That reason may have lapsed since `Number` was opened, and nobody has run it.
- It did not find the earlier `ZZ128` prototype that the curator remembered, and said so.
- It held its ground on one point: the checker's own list of integer types with their ranges. No decision covers it, two documents disagree on it, and it must be settled before the table of representations (rung C1). One wrong answer is real today: `seven() = 3 + 4` is `false` when compiled, for a user's own integer type.
- It took back its default in 710. `AnyIntegral` stays closed, and the library's lists get an `else`.

The curator answered with a question: "So you see why I was saying you were being dogmatic and I think we should be more pragmatic?" (`9aea6335-f79c`). The coordinator took that as agreement: one concrete fault to fix, and the rest waits for its own case (`12079334-4bf4`). P-208 was removed at 16:00, and 710 and 711 were corrected (`57b52af253`, `64a5cd35-b724`). On 23 December the study went into `coordinator/evidence/anyintegral-closed-context-2026-12-22.md`, and the 128-bit integers into PLAN (`b27928a146`). Items 710 and 711 are still in the review queue today.

**What I would tell a colleague.** A remark that comes with a request for a probe is a direction, not a decision to record. When the curator says that a text is not what they meant, neither a softer nor a harder wording helps, and a copy of yourself has the same gaps as you. Look first at the decisions that it touches and why they were made, then say what goes, what stays, and why.

## The account, held against the days

The account tells the same episode as my page, and its main line is right: the three forms, the refusal, the two workers, the sentence-by-sentence check, and the one point that was kept. What follows is in order of weight.

**What it lacks**

1. **The pointer to the study that settled the matter.** `docs` names only the review of the special cases, which judged by P-208. The Opus worker's study, on which the coordinator's final view rests, was saved on 23 December as `explorations/coordinator/evidence/anyintegral-closed-context-2026-12-22.md` (`b27928a146`). It also corrects that review in two places. A later worker on `AnyIntegral` or `ZZ128` would be sent to the weaker of the two reports. `docs` should name both, and say which corrects the other.
2. **The answer to the curator's question.** They asked how much is hard-coded, and whether a user's `ZZ128` could plug in. The account says only that the review "sorted 47 places". The result was: 20 necessary, 15 special cases, 12 leftovers; most of the 15 added by the revival; 45 of 76 checks passed by a user's `ZZ128`, while `SUM`, `PROD`, vector sums, shift counts and exponents fail (`2386f2fb-ea51`). The coordinator opened that message with "your suspicion was right". Without it, the reader may think that the curator's worry was unfounded, when only the entry was. Two sentences would do.
3. **The warning that came nearly three hours before the refusal.** Under `why` the account says "Nobody asked which decision the entry would overrule". As a statement about the briefs that is fair. But the worker on the review reported that its two proposals would change P-44 and P-174, and the coordinator told the curator so at 12:51 and 12:52 (`2386f2fb-ea51`, `61360206-d1df`). The conflict was in plain sight, and it was read as a reason to change the older decisions, not as a reason to doubt the new entry. That is the most useful lesson for somebody with the like work: when a fresh entry collides with an older decision, doubt the fresh one first. The account names only P-44 and the proposal on `AnyIntegral`. It leaves out the second proposal, on computed constants, which went against P-174.
4. **The curator's own strong words.** `matter` gives their view mildly. They also said "that path must be open" and "we should not be including special cases and hacks for these kind of things" (`45411327-df03`). A reader who was not there can't see why a copy came back with a law, and will think the mistake easier to avoid than it was. The words did sound like a rule. What showed that they were not one was the context.
5. **Why `AnyIntegral` is closed.** The account says "a reason that has to do with arrays" and stops. The reason is the operators between an array and a number. It may have lapsed since `Number` was opened, and no run has shown it (`6a65a906-4d9b`). One sentence would save the next reader a search.
6. **Where the coordinator held against the curator's memory.** The curator believed that `ZZ128` had been prototyped earlier. The coordinator said that it had found no prototype. The account says that the scout reported what it had not found, but not what that was.

**What it has wrong, or nearly**

1. **`done` makes one fault out of two questions.** It says that the checker's table of types by name is the fault, and that `3 + 4` gives a wrong answer. This follows the coordinator's message of 15:49, but the sources separate them. By ledger row R-1624 the wrong answer comes from the checker giving a constant no conversion at a type that the library does not declare, which departs from P-174 as it stands. Where the checker learns the ranges is another question, which was added to item 711 as its second half. `open` names only the ranges. Still open as well are whether a computed constant is a numeral at every type, and item 710.
2. **"It stays closed" sounds decided.** Only the coordinator's default was turned round. Item 710 still waits for the curator in the review queue.
3. **`worked` says that the entry went "for another reason, that the curator had not signed it".** The coordinator did write "since you didn't sign it" (`12079334-4bf4`). But seven minutes earlier it had argued on the merits that the entry should go (`6a65a906-4d9b`), and the account says so itself under `method`. As it stands, the sentence makes a reasoned retreat look like plain compliance, which is just what the curator had asked it not to be.
4. **`not_taken` tells half of the matter of the second worker.** After the curator's remark, the worker's task was cut to condensing the reports that the index lists (`498696a9-0d93`). The remark was taken, and the study that "did the work" was the smaller one. The lesson is to search the index before writing such a brief, and it belongs in `method`.

**What has no place in it.** Nothing. The thread on numerals beside typed values, the lost message in the app and the talk about hooks ran between these messages, and the account rightly leaves them out.

**What it has better than my page**

- It says plainly that the review could not speak for the entry, since it had judged by the entry. I only mention that the review sorted by it.
- It describes the method so that somebody can repeat it: each sentence against the other decisions, then the reverse question of what only this entry holds.
- It is right about the copy where my page is wrong. I wrote that the copy reread only that day's words. It also read the histories of P-190, P-192 and P-204, which all point the same way as the entry. So the trouble was not too little reading but reading only what agrees. P-44 and P-174 were in the coordinator's context at that hour too, and were not held against the entry.

## The three things

**Would somebody who was there find the days again?** Yes. The order, the turns and the tone are right. They would miss the result of the review, and they would object to the sentence that the entry went only because it was not signed.

**What would somebody with the like work do differently?** They would not write a remark into POSITIONS from a brief before the curator has seen the text. Before they reword an entry that the curator rejects, they would check it sentence by sentence against the decisions that it might overrule. They would also argue a view instead of giving in. They would not learn from it to take a collision with an older decision as a warning sign, nor where the settled study lies.

**Grade: 4.** The lesson is sound and well told. The study's place, the result of the review, the two proposals that collided with older decisions, and the corrections to `done` and `worked` should go in.

**What in its build brought this about.** The account is built around one question, how a remark became a law. So the topic's other half, what the review found, appears only as a by-product of the mistake. The `done` field repeats the coordinator's closing message and was not checked against item 711 or the ledger. `docs` and `commits` stop at the evening of 22 December, so the study that was filed the next day is missing.
