# The element types of `Vector` and `Matrix`, and P-86: 2026-10-20 to 2026-10-21

## The days, before the account was opened

**What brought it up.** Batch 20 had landed, and the curator chose to go through the review items that it had built on, one per message (a9e2b8d7). The first was item 31 of the review queue: the library lets only a type that is a `Number` and a `MultiplicativeRing` be an element of `Vector` or `Matrix`. That rule had landed on 10 October. It was still on the list because a judgement had said that it "bends the letter" of P-86, an entry among the curator's decisions: "no blanket ring bound that would exclude integer arrays".

**Three attempts failed.**
1. The first (5991ebcf) gave four options. Three of them undid landed work, and no reason was given why anyone would want them. The curator: "cargo cult. The skill asks you to offer options, so you come up with options"; and "what have we landed? Why is it raised as a question?" (1aa8494d).
2. The second (9f0aa7d8) said what had landed, but rested the question on "your rule P-86". The curator took it to be about multiplying a matrix by a number and about `where` clauses, did not recognize P-86 as their own words, could not read "no number type with plus and no times", and asked for a scout on where P-86 came from (795d3fbd).
3. The third (c284cf13) was plainer and said that there was probably nothing to decide. The curator was still lost. They blamed the long context (537K tokens) and ordered a fresh Opus and a fresh Fable to explain the item (85818fdb).

**The test.** The coordinator gave both workers its failed attempts. The curator objected that this tests nothing: they wanted to know whether the context's length or the framing was at fault, so a third worker was to get only the original reasoning, "do not try to influence the result to be better" (1b3f4f92, c6a8f852). The results were to go into one Markdown file, not the chat (cd934dbe). That file is `explorations/reviews/item31-drafts.md`; it also holds the briefs and the scout's report.

**What came back.**
- The blind Opus was told only to put the item as an ask, with P-86 called "his position". It wrote a well-made ask on that false premise. It alone saw that C4's `gather` and the APL program's `ravel` only copy elements and yet would be refused by the checker.
- The other two were told to find out whether a decision remains at all, and to check P-86 against the curator's words. Both found that P-86 was not the curator's. The Opus listed five stale "answer pending" places. Fable quoted option 1 of an older ask as option 2, and made out of it a decision by the curator that never was.
- The scout: on 26 September the curator had said "Yes" to carrying the checks of Astra's review into one batch's briefs. The coordinator's summary of them went into the record, was moved to the history as done, and on 30 September a bulk rewrite put it back as a standing rule, with no reason given. Its premise had been false since 27 September.

So the framing was at fault, and behind it the record: a fresh worker with the same framing made the same mistake. The briefs differed too, so the test does not show that the long context did no harm.

**The quarrel over the drafts.** The curator read them as contradicting each other and stopped all batches until the record is verified (b178bc78). The coordinator answered that two of them agree and the blind one is the odd one (8be4ec00). The curator: "I don't need the gaslighting"; they wanted to know where their own reading was off (1920fbf4). After a compaction and a light boot, the coordinator checked each point on which the drafts differ against its source, said where the curator's reading was off, and said what each draft had found and missed (4a24a2fd). The curator called that "very well grounded" (94851b1f). Nothing was broken: C4 had never reached the checker (497656dc).

**How it ended.** From here the talk went over to an audit of all 85 positions, modelled on the scout's brief. P-86 itself was left hanging until the curator asked what had become of it (c5624340): "we didn't decide" (a9b00ee4). It was struck with the curator's yes, and its one live point went into item 31 (4f0e379c, b70b0755, commit `93b7c921e7`). In that yes the curator rejected "add times to `gather`" as a solution, since the function only copies. The coordinator agreed, and found that the curator had asked for the better form on 16 October already: a matrix is a ring only if its elements are. A probe was put off until after the audit.

**Later.** I found no message in which item 31 was put to the curator again. A triage settled it on 8 December: one bound stays (`review-queue-history.md:290`). `gather` and `ravel` name the ring today, which is the workaround that the curator had objected to.

**What I would tell a colleague.** Before you ask the curator about "your rule", look up the message behind it. If they do not understand a question, first ask whether there is one. An option needs somebody who would want it. A worker who is told to write an ask writes one; a worker who is asked whether a decision remains can say no. When several answers come back, say what each found alone, before you say that they agree.

## The account against the days

I found no wrong fact in it. I checked these at the sources: who found what in the three drafts, Fable's mistaken quotation (`array-judgements-popl-check.md:108`), that the informed Opus had read the whole review, the history of P-86, the error counts, the one-time boot, and the strike. What follows is about gaps and weight, the weightiest first.

1. **The result of the blind test is missing.** The account tells why the curator wanted it (course 4), and in "open" says only that the influence of the long context "was not settled". That is fair, but the test did show something, and the coordinator said it (8be4ec00): a fresh Opus with an empty context, given the coordinator's framing, made the coordinator's mistake. So a short context does not help where the framing is false. Course 6 has half a sentence on it ("misled by its framing") and does not say what the framing was. Two facts belong there: the blind brief called P-86 "his position", and it ordered "Put item 31 to the curator as one ask". A worker with that order cannot easily answer that there is nothing to ask. The reader who was not there needs exactly this when they write a brief, and now has to infer it from the list of what the other brief contained.

2. **Course 6 can be misread on what the curator refused.** "The curator did not accept this" follows two claims: that two drafts agreed, and that the blind one had been misled by its framing. The curator refused only the first (1920fbf4). On the second they said something close to it themselves: that the prompt of the informed workers had triggered the check.

3. **The curator's own question of 16 October is missing.** On 21 October the coordinator admitted that the curator had asked five days earlier whether matrices should have their arithmetic "only if their elements are numbers that have these traits", and that the answer then had missed it (c6e23b6e, b70b0755). This is the conditional extension that the account names at the end as the coordinator's idea. Somebody who was there would miss it, and the next reader loses the lesson that the curator's lay question held the design.

4. **What the unclear asks did to the curator is missing.** The long message of 21 October says that they had accepted such text because they know less about language theory, that they learn nothing because the changes come too fast, and that they had "abdicated all the learning and responsibility" (94851b1f). The account takes three other things from this message. This one explains why an unclear ask is serious: the curator does not always object, and may simply agree. The coordinator promised a proposal on the pace (497656dc). If another account of these days tells this, a pointer is enough.

5. **"The explanation held" is a little too strong.** The curator called it "very well grounded" and said they were about to read it for the third time. In the same message they thought that the rule had landed with batch 20 and did not understand the point about Fable. On the next evening they asked what the synthesis of the three drafts was supposed to be (c5624340). The explanation was accepted, not fully understood. The section "explanation" presents it as a pattern to copy, so this limit should be said.

6. **The end of item 31 is not told, and "open" reads as if it were open today.** It was settled by a triage on 8 December, without a question to the curator that I could find: the one rule stays (`review-queue-history.md:290`). `gather` and `ravel` now ask for times, which is the way the curator had refused. This lies outside the account's days, but one sentence with the pointer would keep a reader from taking up a closed question, and would show that the curator's objection did not reach the triage's text.

7. **Small:** the date of the rewriting that made P-86 a standing rule (30 September) is left out, though "27 September" appears later without it. With both dates one sees that the rule was already groundless when it was made.

**What the account has better than my page.** It keeps the substance of the explanation that worked, step by step, and the orders in the informed brief, with the sentence on options that can be reused as it stands. It says what the other way would have gained. It tells the matter of the boot note and the skill, and why no gate could have shown the problem with the two functions. Its "open" names more reasons than mine why the test settles little.

**Nothing in it is foreign to the matter.** The one-time boot (course 7) is at the edge, but it belongs to how the good explanation came about.

## Judgement

**Would somebody who was there find the days again?** Yes. The three failures, the quarrel over whether the drafts agree, the fresh start and the late strike are all there, in order and in the right proportion. They would miss their own question of 16 October and the confession of 21 October.

**What would somebody with the like work do differently?** They would look for the curator's message behind an entry before they call it the curator's rule. They would offer only options that somebody would choose. They would send a fresh worker to the sources with the question whether a decision remains, and would compare several drafts at the sources before they speak of agreement. They would begin an explanation with the curator's own reading. They would less surely learn that a fresh worker with the old framing repeats the old mistake, since the account does not say so.

**Grade: 4.** It is correct, readable without the talk, and useful. Points 1 and 2 should be mended, and 3 to 6 each need a sentence or two.

**What in the way it is built brought the gaps about.** The story is divided over "course", "drafts", "explanation", "outcome" and "open". The test is ordered in "course", its material lies in "drafts", and its limits in "open", so no section had the task of stating its result. The sections also follow the coordinator's texts closely. What the curator said about themselves, and what they had asked days before, fits under none of them.
