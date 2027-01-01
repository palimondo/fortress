<!-- A reader's second look at the episode of 29 September 2026: the review of the curator's decisions on Fortress's types and library, and the POPL 2019 paper. First the days, written before the account was opened; then the account held against them. -->

# The days, told before the account was opened

**What brought it up.** In the morning of 29 September the curator had answered two hard questions on types for the next batch (7b). On item 30, which instance of a generic declaration runs beside a plain one, they said "only option one makes sense", and asked why it had been a question at all (`125c2e0f-fd0d`). At 12:17 they stepped back (`b093c6c6-0377`). They take decisions whose consequences they do not fully understand, they have read neither the specification, nor the type papers, nor the library, and they feel "very much out of my depth". Could a top-tier model review the decisions: are they in the spirit of Fortress, do they contradict the designers' latest word, or have they "gone astray"? They gave the standard too: the one program compiled and fast is the "guiding star", unfinished corners are accepted, and the spirit of Fortress is kept.

**The review.** The coordinator split it in two (`a4cf8c97-943e`). An Opus worker mapped the evidence for 29 decisions, each with the designers' latest word, the alternatives, what it set off, and the doubts on record, and added two lists: 22 intentions that no plan carries, 14 places where decisions pull against each other (`8b35d782b`). A Fable judge then checked the deciding sources and wrote verdicts, a primer for somebody who has read none of it, and eleven questions (`9172ab41f`). It took 52 minutes from the request to the answer. The evidence worker also noticed that the curator's standard, which its brief called recorded, was not in POSITIONS; it was added before the judge read (`8cac32f0-8b2b`).

**The answer** (`650e9d6c-299a`): not gone astray. The large calls (one library, the exclusion rule with a flat number tower, sizes in the types, `comprises` read on values, conversions that never change which declaration runs) go where the type group's own implementers went. Two small errors: `floor` on a float returning an unbounded integer (row 330), whose reason the later flattening had removed; and batch 7's written bound `extends Object` on `fail`, which turned a refusal at compile time into a crash at load (row 447). The real risk was of omission: the switch-over's natives, the sized model and the store under `double[]` had no design.

**Going through the eleven.** The curator asked which items touch the next run, and took those first (`7ef9480f-c6a5`): 8, 3, 7 and 9. They retold each in their own words and asked to be corrected, and some retellings were wrong: `Any` against `Bottom` and `Object` (`2240f68f-16cc`), item 2 as a compile-time error (`cbc44783-e55b`, corrected in `d53cc7f3-4885`). They met items 15, 22 and 23 of batch 7b as if for the first time: those had sat in the plan with defaults and had never been put to them (`245ee9ae-83ba`, `2c19e353-c9a7`). By 15:49 all eleven were answered (`73a037c8-fa65`, `8b13b5bb-98f4`), 5 and 6 as workers that ran beside the batches. Probe Q's result was decided in between: the library gets the numeral's own type in batch 8, walk only once it has static types.

**The paper.** At 16:03 the curator asked whether the PDFs were on this machine, above all "some kind of type paper" (`3502e146-3e55`). The coordinator said that nothing needed uploading, and mentioned in passing that POPL 2019 was only cited by its DOI (`f0b11f94-b558`). "That was exactly my point" (`480e7623-738a`). The judge had called the paper one of the group's positions from notes at second hand. The download from the internet archive failed for about twenty minutes before the curator, asking, heard of it (`66fc8606-5c59`); the address had never been written into the notes (`36ebeaf9-9c93`). The curator fetched the PDF from ACM in a browser (`68e85e8b-d149`). They had already asked that the same judge look again, in case the paper "contains important information" (`87d02152-a40f`).

**What the paper changed** (`c39a411ad`, `5bb1507b-984d`). The large calls stood. One rule fell on three smaller answers, two of them given that same day. A type parameter that the arguments do not fix takes the intersection of its upper bounds, narrowed by the call's static result type; never `Bottom`, never the value's type alone. The authors say that they could not prove the older rule, the one just chosen for item 30. So item 30's instance, the `throw` for row 447 and the inference chapter's union were replaced. Batch 7b was held for it. The curator brought Astra's reading too (`f81f859a-4623`): no obstacle for 7b, but the proof for item 26 covers ground declarations only. Then they decided by their standing rule: the team's later work supersedes its earlier (`7d3b18bb-a8b6`, 17:34).

**The end.** At 17:44 they settled 22 and 23, item 22 on the coordinator's recommendation without understanding it, and asked to have it explained later (`23c47f58-ec87`); I found no such explanation in the days that followed. The day's decisions went into POSITIONS (`dd81491fd`) and into 7b's record. The worker who wrote them there found an over-reading: the paper states the rule for its run-time dispatcher only, and its one static example gives a union. So the bound at compile time is the revival's own extension. The coordinator told the curator so and kept it as the default (`8c0a33ba-fafa`, 18:03). At 17:49 the curator had stopped 7b (`1ddc3cb0-5167`), and the talk turned to what a batch costs.

**What came of it.** 7b stated the rule in the specification and landed on 30 September. Batch 8 built it in the checker (`f3032eed8`), together with the order of attempts, and the numeral type in the library (`9d2e4c856`). On 3 October the three written `extends Object` bounds were dropped as obsolete (`33a040e8-dc83`). The rule stands today as P-48.

**What I would hand on.** Such a review is worth its hour when decisions pile up that their maker cannot judge. Give the judge the primary sources, and look first which of them are on disk: the one that was missing held the only correction to an answer of that day. When a later decision removes the reason for an earlier one, the earlier one has to be read again. And a judge's reading of a source is checked once more by whoever writes it into the specification.

# The account held against the days

I checked the account's claims against the talk, the three reports in `reviews/decisions-review/`, the workers' briefs and returns, and the commits. Nearly all of them hold, down to the minutes and the 2M tokens. The weightiest points come first.

## What it has wrong

1. **Why the reason for `floor` was lost.** The account says that the subtypes were given up three days later, and that the brief for that step had listed that the reason "must be given anew, but nobody went back to it". Two steps removed the reason, and the account knows only the first. The brief of 24 September says: "row 330's rationale is restated on coercion with its decision unchanged" (`reviews/exclusion-design-brief.md:140`). So it expected the reason to live on, with a conversion in place of the subtype. Then answer 8 of 26 September made the conversion from `ZZ` to `RR64` explicit, and only that ended it. The map says so in its entry D6, point 5. This matters for the reader who was not there, because `floor` is the account's main example for its lesson in `open`. As told, the lesson is "do what the brief listed". The real one is harder: a reason that had been moved onto a new footing lost that footing two days later, by a decision that did not mention it.

2. **The order at the decision on the paper's rule.** The account says that the curator decided by the principle that later work replaces earlier, "after asking whether Fable agrees". In `7d3b18bb-a8b6` the decision comes first ("So you can record that"), and the question about Fable follows in the same message. The answer came after the decision (`573d59c0-9382`). Small, but the one who was there would notice: the principle alone carried the decision.

3. **The three defaults of batch 7b.** "They had them put to them as well" holds for two of the three. Items 22 and 23 were put to them (`5cf2774b-37e3`). Item 15, arithmetic in an array's size, went into the array worker's questions instead (`2c19e353-c9a7`), and was still open that evening.

4. **The bound on the native declaration.** "There it was harmless" stands as a fact. It was the judge's opinion, taken over from batch 7's record. On 3 October the same bound turned out to refuse 18 places in the library, among them the natives under every `println`, and it was dropped (`33a040e8-dc83`). "The judge held it harmless there" would be true then and now.

## What it lacks

1. **Two of the eleven answers that settle something lasting.** Item 7: that the interpreter chooses conversions by the run-time value, against the specification, was accepted as its limit until it has static types (`55e9767f-a430`, `8d4790f8-34ad`). The `outcome` tells the like of it for the paper's rule, but not this one. Item 11: the goal had named the "July 2012 draft" as the standard, and that was only the date of an import; the team last edited the text in December 2010, and the revival treats it as a living document (`72013346-2f2a`). That changed the goal's wording in POSITIONS and in CLAUDE.md. A later reader who asks why the standard is worded as it is will not find this account. One sentence for each is enough. Items 8 and 10 can stay out.

2. **The names under which the record keeps these things.** The account names no ledger row: not 330 for `floor`, 447 for `fail`, 508 for the checker's order, 516 for the union. Commits, reports and the plan all use them, so somebody who comes from a row does not reach this account by a search, and somebody who reads it cannot go on from it to the row. The numbers belong in `docs` or in brackets in `outcome`, not in the story.

It rightly says nothing of the numeral switch that was decided in the same hours, since that is an episode of its own. A half sentence that item 8 went over into it would spare the one who was there a search.

## What it has that is not of this matter

Almost nothing. The two workers' results on natives and arrays (`outcome`, third paragraph) belong to other work, but they came out of this review, and two sentences are not too much. The backup's redaction is mentioned only because it is how the paper came up.

## What it has better than mine

- It explains how the gap in the sources arose: on 23 September a worker searched the paper for one question and printed a part, and its note did not say how much was left unread; the map and the judgement both cited the note without saying so. I had only "notes at second hand". This is the most useful thing in the account.
- It tells that the specification contradicts itself on the number types, and that the curator had been shown only the side that spoke against their decision.
- It tells that the second worker on the paper found the contradiction on item 30 independently.
- `method` gives the make-up of the map, the judgement and the second reading so that they can be used again. I had nothing like it.
- `open` names three things that no rule provided for. They follow from the story and are not added on.

Mine has what happened afterwards (built in batch 8, the bounds dropped on 3 October, the rule now P-48). The account keeps to its day, and I do not count that against it.

## The three answers

**Would somebody who was there find the days again?** Yes. The worry that started it, the eleven questions retold one by one, the confusion over `floor`, the paper that was "not needed", the upload, and noon's answer falling by evening are all there, in order and with their causes. They would stumble at the order of the last decision, and would miss items 7 and 11.

**What would somebody with the like work do differently because of it?** They would split such a review into a map without verdicts and a judge who opens the sources. Before it starts they would check which of the designers' latest papers are on disk and were read whole. They would put the questions that touch the next batch first, one at a time, and let the curator say them back. They would have the worker who writes a judgement into the specification read the cited pages again. What they would not learn correctly is how the reason for `floor` was lost.

**Grade: 4.** It needs the four corrections above and two added sentences, no new building.

**What in the way it is built brought the faults about.** `course` runs to about 1,300 words in one thread, and each of its parts is pressed into a cause and its effect. Where a cause had two steps (`floor`) or a list had an exception (the three defaults), the shorter sentence won. The eleven answers are spread over `course` and `outcome` by what made a good story, and no place had to account for all of them, so that two lasting ones fell out without a trace. A line in `outcome` that goes through the eleven by name, with the rows, would have shown it.
