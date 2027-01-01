# 29 September: the review of the curator's decisions, and the paper of 2019

## The days, read before the account

**What brought it up.** At midday the curator learned that item 30 (which declaration runs when a generic one stands beside a plain one) had been put to them as open although their own decision of the evening before had settled it (`aff0d119-e12e`). The explanation named a cascade from one earlier answer to the next. They wrote that they were deciding about the type system "very much out of my depth", had read neither the specification nor the papers nor the library, and asked for a thorough review by Fable: were they finishing what the designers intended, or had they "gone astray" (`b093c6c6-0377`, 12:17).

**The review.** The coordinator split it in two (`a4cf8c97-943e`). An Opus worker mapped the evidence in 25 minutes, without a verdict: 29 entries of decisions, 22 intentions of the designers that no plan carries, 14 places where decisions pull against each other (`8b35d782bb`). That worker also found that the standard which its brief ascribed to the record (pragmatic calls, true to the spirit) was not in POSITIONS; the coordinator added it before the judge read it (`8cac32f0-8b2b`, `dd55a31ad2`). Fable then judged each decision at the primary sources, with a primer for somebody who has read none of them (`9172ab41f8`, page published, `650e9d6c-299a`, 13:09). The answer: not astray. The large calls follow what the team's implementers built or wrote last. Two small errors: `floor` on a float returning an unbounded integer (row 330), whose reason had fallen with the flat number tower, and the written bound `extends Object` on `fail` (row 447), which turned a refusal by the checker into a crash at load. The real risk lay in what nobody had designed: the switch-over to one library, the sized model, the unboxed arrays.

**The eleven questions.** The curator asked first which of them touched the next runs (`7ef9480f-c6a5`), and got an order: 8, then 3, 7 and 9, then 5 and 6. They answered one at a time, mostly by saying the question back in their own words and asking whether that was right. The coordinator corrected the picture each time: `Any` is the top and `Bottom` the opposite end (`f1bc8d71-d5cf`); walk will not use the checker's types by itself (`8d4790f8-34ad`); item 2 is no compile-time error (`d53cc7f3-4885`). All eleven were taken at the recommendation by 15:49 (`57cc5a9e-cca4`, `b38c35e6-019d`, `55e9767f-a430`, `292854de-7c81`, `245ee9ae-83ba`, `73a037c8-fa65`, `8b13b5bb-98f4`, `72013346-2f2a`), the demos on a condition: respell them only if later work would not make them run. Items 5 and 6 were no questions of language but go-aheads for two workers, which the curator at first could not tell (`2c19e353-c9a7`, `5ddcf847-6c24`). Batch 7b's own items 15, 22 and 23 turned out never to have been shown to them.

**The paper.** At 16:03 the curator asked, by way of the backup's redaction, whether the PDFs were on this machine, among them "some kind of type paper" (`3502e146-3e55`). The coordinator said that nothing needed uploading, and in the same message that the POPL 2019 paper was cited only by its DOI (`f0b11f94-b558`). "That was exactly my point" (`480e7623-738a`). The record knew the paper from a literature note of 23 September, made from a download of which only passages were printed; the full text was lost with the old container, and the note did not give the address (`99643284-566f`, `36ebeaf9-9c93`). The curator asked that the judge be sent back once the paper was in (`87d02152-a40f`). The archive kept dropping the connection for about 20 minutes, and the curator heard of it only on asking (`66fc8606-5c59`, `2c66e58c-29cb`). They downloaded the PDF from the ACM address and uploaded it at 16:40 (`68e85e8b-d149`).

**What the full text changed.** The same judge, its review still in context, read all 28 pages and wrote `popl-recheck.md` in under ten minutes (`c39a411adf`). The large decisions stood, `Any` as the implicit bound now in the paper's own words. But the paper contradicted two answers given hours before, item 30's instance and audit item 2, and one sentence of batch N's inference chapter. Where a call's arguments do not fix a type parameter, the designers take the intersection of its upper bounds, narrowed by the call's static result type. They say that they could not prove the rule which takes it from the value (p. 11:25). The coordinator put this as one question and held batch 7b (`5bb1507b-984d`, 16:52). The curator, away and then busy with the backup and its hooks, asked again at 17:21 (`bf4b084c-3cfc`), brought Astra's word that the limited proof for item 26 holds for ground declarations only (`f81f859a-4623`), and at 17:34 decided by principle, not by following the type theory: the team's later work supersedes the earlier (`7d3b18bb-a8b6`). At 17:44 they took the defaults on 22 and 23, with 22 to be explained later (`23c47f58-ec87`).

**What came of it.**
- Recorded in `dd81491fd2`; written into batch 7b's record (`0868759004`, `a108d9fcfc`), which landed on 30 September. The checker's half went into batch 8 (`86ab2c8e-c866`). The `extends Object` bounds went in batch 10 as an obsolete stopgap (`33a040e8-dc83`, `a90b8524-241d`). The rule is P-48 today, `floor` is P-68.
- One correction by the coordinator the same evening: "never a union" is the paper's word for run time only; at compile time it is the revival's own extension (`8c0a33ba-fafa`).
- The rule has an edge that the recheck named: the paper's proof forbids a method's type parameter in its own bound, as in `SUM`. That became a question of its own on 3 October (`d0be7c75-eebc`).
- Item 9, `NN32` into `RR64`, did not last: a second review of the type decisions advised withdrawing it on 23 October, since it contradicted another decision and turned two team tests red (`7b86ae9c-94d8`); it was withdrawn on 20 December.
- The paper was missed again on 10 October, when two judgements on arrays were made without it. Only then did the skills name the late sources for every judgement on a type rule (`9fa3bf4f-77ac`, `13e656b6-12e3`, `1247e6c87d`, `be000aa078`), and only then was the PDF committed (`afc1d8c392`).
- I found no later message that gives the promised explanation of item 22.

**What I would tell a successor.** The review was worth it less for its verdict than for the errors it found while they cost one entry each. Its weak point was a source known at second hand: neither the evidence map nor the judgement told the curator that the group's last published word had not been read, and it took the curator's half-remembered question to find out. Two of the day's answers fell within hours for that reason.

---

## The two accounts, held against the days

I read `09-29-decisions-audit.yaml` ("the audit account") and `09-29-popl-paper-at-second-hand.yaml` ("the paper account") together. I checked their claims on `floor`, `fail`, the native functions, item 30's judgement, the union and the paper's history against the reports and commits. I did not recount the token sums.

### What they lack

1. **What became of it after the day. This matters most to a later reader.** Both end on the evening of 29 September, and the `open` of the paper account is no longer true in either of its points.
   - It says that no rule makes a judge's brief name the group's latest papers. On 10 October two judgements on arrays had again been made without the paper, and then the skills got that rule (`9fa3bf4f-77ac`, `13e656b6-12e3`, `1247e6c87d`, `be000aa078`). The second miss is the best proof of the account's own lesson, and it is not told.
   - It says that the PDF lies only in this container. It was committed on 10 October (`afc1d8c392`) and lies in `Papers/Variance/` since 30 October (`b8ae2a702c`).
   - A reader would propose a rule that exists, or look for a file in the wrong place.
2. **One of the eleven recommendations was itself wrong, and the audit account does not know it.** It says that all eleven were answered as the judge recommended, and tells of one that fell, the remedy for `fail`. The judge also recommended that `NN32` convert into `RR64`, and the curator agreed at once (`292854de-7c81`). Built, it contradicted the decision on mixed widths and turned two team tests red. A second review advised withdrawing it on 23 October (`7b86ae9c-94d8`), and it was withdrawn on 20 December. The lesson for a reader: an audit's small recommendations need the same check as the decisions that it audits.
3. **The third error that the judge ranked.** The checker as landed contradicted the curator's own decision of 28 September on conversions (row 508, item 4). The audit account says "Two decisions did not hold" and stops there. That the code had strayed from a decision is another kind of finding than a bad decision, and the curator read it at first as a reproach to them (`183c2a81-6c62`, `68931016-d080`). Somebody who was there would miss it.
4. **The limit of the paper's rule.** The recheck says that the paper's proof forbids a method's type parameter in its own bound, so it does not cover `SUM`, `BIG MAX` or the `Integral` family. The paper account gives the rule without this limit. The gap came back as a question on 3 October (`d0be7c75-eebc`) and again on 10 October (`4be3a695-a8e4`). Somebody who applies the rule from the account would apply it there too.

### What stood between the two and is told in neither

- **Astra's word on the proof for item 26** (`f81f859a-4623`): it holds for ground declarations only, and where dispatch must choose type arguments, one instance has to meet all the promised result types. The coordinator saw that this is the very case which the paper's rule handles (`d0260aff-87b8`). It is a second, independent reason for the rule, and it went into batch 7b's record.
- **The numeral switch.** Probe Q came back in the middle of the eleven questions. Its answer, option 3, retired the run for which the curator had accepted item 8 an hour earlier (`57cc5a9e-cca4`, `4beac1cd-4fbd`, `73a037c8-fa65`). It may well have its own account; here one sentence would do.
- **What set the curator off.** Just before asking for the audit, they had learned that item 30 had been put to them although they had decided it the evening before (`aff0d119-e12e`). The audit account names only the cascade of questions, not this.

### What they have wrong

- The paper account says of the two judges: "Neither judge was pointed to it." For the brief this is right. But the evidence map, which the second judge worked from, names the paper twice with the literature note, and the judge cited the paper from there. So the judge had the pointer, and neither map nor judgement said that the paper was known only at second hand. That is a sharper lesson than the one told. The account does say itself that the judge cited the paper for another rule, so the two sentences sit badly together.
- Its title says that the paper replaced "three answers of the curator's". The third was a sentence that batch N had written into the inference chapter, as the body says. This is small.
- I found nothing wrong in the audit account.

Neither account has matter that is not of these days.

### What they have better than my page

- **The causes.** The audit account shows that the brief of 24 September had already listed that the reason for `floor` must be given anew, and that nobody went back to it. It shows why the bound was harmless on native functions and not on `fail`. The paper account shows how the gap of 23 September arose: one narrow question, a search for its words, and a note that does not say how much was left unread. My page has only the result.
- **The method**, told so that it can be repeated: a map without a verdict, two lists across all decisions, three possible verdicts, and a question to the judge about the cost of a reversal.
- **Who found what.** The worker who wrote the rule into batch 7b's record found the judge's error on the union by reading the pages again. I had credited the coordinator. Two readers found the contradiction on item 30 independently, because both had been given the list of decisions.
- **The lesson that stays open:** nothing leads from a new decision back to the earlier ones whose reasons it removes.

### The three things asked for

**Would somebody who was there find the days again?** Yes, mostly. The worry, the verdict, the talk over the eleven questions and the hunt for the paper are all there and recognisable. They would miss the order of the afternoon, in which the questions, the numeral switch, the backup and the paper ran into each other, and the checker's order of attempts.

**What would somebody with the like work before them do differently?** They would have the evidence mapped before it is judged, ask for the tensions between decisions, send the judge to the sources, read a deciding paper whole against a list of decisions, and keep its address and text. That is real use. Without the later events they would trust the audit's small recommendations too far, and they would take two closed points for open.

**Grade: 4** for the two together. The audit account is a 4, the paper account a 4 as well. Repairs needed: bring the two `open` parts up to date, add the withdrawn recommendation, row 508 and the limit of the rule, and correct the sentence on the pointer.

**What in their build brought the shortfall about.**
- The part `open` is written as of the day's end, and nothing in the form asks what became of it. So the accounts freeze at the evening.
- The parts `wrong` and `why` ask for decisions that failed. A finding of another kind, code that departs from a good decision, has no place and dropped out without a word.
- The cut into two accounts follows two lessons, and each is the clearer for it. But the remedy for `fail` is told in both, and what belonged to neither lesson, such as Astra's word, fell between them.
