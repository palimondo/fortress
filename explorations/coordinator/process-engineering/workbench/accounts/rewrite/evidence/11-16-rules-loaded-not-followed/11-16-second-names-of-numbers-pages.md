# The second names of the built-in number types, 16 November 2026

Times are UTC. The first part was written and saved before the account was opened; afterwards only its pronouns for the curator were changed.

## The days, from the sources

**What brought it up.** After a compaction and a light boot, the coordinator listed its next questions for the curator, among them "whether a built-in number is one closed type on the compiled path" (960b44ec-2369, 00:23). The curator quoted the fuller line from the direction page, "Recommended: yes, with the second name of each number type merged away", and wrote "WTF?" (d50da9d8-0df8, 00:31). The coordinator explained the matter: the interpreter's library declares `trait ZZ32 comprises { Int }` with `value object Int extends ZZ32`, and has four more such pairs (`Long`, `BigNum`, `UnsignedLong`, `Float`). The compiler's library has an open `trait ZZ32`. It ended with "I owe you that as a proper question" (1ec84702-c565). They answered: "launch a scout. We've been through this before" (4479ed08-4bc6).

**The search took three passes, and each of the last two came from the curator's doubt.**

1. The first pass searched by words. It found the curator's sentences of 6 November, "we create a problem for ourselves by keeping this duality" (f1900822-d943) and "these should not be visible to the program" (cb8fd575-7ac0), and others of 8 and 13 November. The coordinator said that the curator had settled it three times and that the five names go (4ea86242-0d04).
2. The curator confirmed, "They go", but was sure of having once worded it more strongly (c5821341-a6d9). The second pass read all the curator's 448 messages since 5 November whole, and drew its result from those alone. The coordinator reported that no message of the curator's had ordered it, that its own proposal of 6 November had gone unanswered, and that they might be thinking of `IntLiteral` and `FloatLiteral` (e304b81f-d0c6).
3. "I'm feeling gaslit right now … Am I misremembering or you didn't search far enough?" (7c47452f-2071). The coordinator took back "no message of yours orders it" as too strong. The third pass read the exchanges on the natives whole, both sides (59c51a8c-5bd9).

**What it found** (5f440e07-78b8). On 6 November at 17:41 the coordinator itself had told the curator that the objects should "go altogether", "the prelude's shape", rather than be made private, and: "I will have the item's default say so" (3977d281-5042). The curator did not contest it. Their next message was about the other half of that answer, GitHub's emails. Then the coordinator's recap of 18:30 said "whether they go private or go altogether, is the rung's to work out" (50a986f3-d2b2). Review-queue item 372, filed at 17:35, was never changed and went on saying "made private". From there the review of 13 November and the direction page raised it as open again. So it was at most an agreement by silence to a proposal, and the curator's exact order came only on 16 November.

**The decision.** The coordinator named one difference: the compiler library's form is an open trait, and `value object ZZ32` cannot be extended. The curator did not understand "extending" (d52d265d-e305). An example with `object MyInt extends ZZ32`, which forces an object around every integer, settled it: "Value object ZZ32 it is" (ce0e9aba-b216, a1cbcf4d-5dcc). They asked whether this clashed with the program's own number type in a `Vector`. It does not: `Number` is open, and `ZZ32` is a leaf below it (26074c15-6295).

**Recording it nearly slipped again.** The coordinator put the decision on the held list and left the rest to a writer after the landing (1cb8fcfb-54ed). The curator asked which parts of the skill were loaded (3cb017cc-01ff, bea4ee25-e19b). The part on the record says that a decision goes into POSITIONS in the next commit, so P-178 was written at 01:42 (ecf526db-6aab, commit 3b1ecb0b2d). A record worker added ledger row 1003, closed queue items 371, 372 and 515, and put the merge into the plan.

**Then the same mistake three more times.**

- The record worker's list of types that P-178 "does not cover" was passed on as open. The streams and array stores were decided, and `Boolean` and `Char` already had the form (be51bbf9-bce3, b6a12182-2dda).
- The exception to P-37, which lets the compiler's library change too, was handed to the curator as the coordinator's own idea, "yours to overturn". Their words of 8 and 9 November settled it (efd2d247-3050, 0324a670-23dd).
- Strings were called a point "to probe first", with no search. Six reports on the index already held the work (29a7a508-7ca6, 04bf2911-6140, 91f2fba2-cc2f).

**What came of it.** P-178 stands. The merge landed in the one library on 17 November (f6e24650e7) and in the compiler's library on 18 November (75f9f2fbf4). The night became a post-mortem (94e7d955-1a3b). That evening the boot changed: POSITIONS is always read whole, and the part on the record is loaded (8b16560989). Yet on 17 November the coordinator again asked the curator about the form in the compiler's library, which P-178's text answered (3024d0b3-4ba0, 009679ec-dd9b).

**For a colleague.** When the curator says that something was discussed, search both sides of the talk: a decision can be a proposal of the coordinator's that the curator let stand. Say what a search covered before saying that nothing is there. When you promise to change an item, change it then, and hold a recap against what was said.

## The account against the days

The account is `11-16-agreement-lost-in-recap.yaml`. I opened no other account, so I cannot say whether a neighbour tells what is missing here.

**What it lacks**

1. **Half of the decision.** "Done" says that the decision was what the curator had said after the first search, that the second names go. P-178 rests on two answers. The second came at 01:29, "Value object ZZ32 it is", after the third search. It settled that a built-in number type is an object which no program can extend, and not the open trait of the compiler's library. This is what lets compiled code hold a bare `int`. The account explains "closed" in "wrong" and never says that the question was answered. The curator would miss the exchange on `MyInt`, in which they came to understand the matter. A stranger would think that the types simply took the shape of the compiler's library, which is wrong.
2. **How the decision nearly slipped again.** "It came into POSITIONS as P-178, 51 minutes after they had said it" sounds like good speed. In fact the coordinator had told the curator that a writer would record it after the batch had landed. It was written at 01:42 only because the curator asked twice which parts of the skill were loaded. The coordinator itself said that this was "the same slide that lost the agreement of 6 November" (ecf526db-6aab). It is the same fault an hour after it was found, so it is the strongest lesson of the night, and the account hides it.
3. **Two of the three relapses.** The account tells the one about the exception to P-37. It does not tell that decided types were passed on as open from a worker's report (be51bbf9-bce3). For strings it tells only the good end, under "worked": a planned probe was dropped. The probe had been planned without a search, and it was dropped because the curator objected sharply (29a7a508-7ca6).
4. **The sequel, in one sentence.** P-178 did not end the matter. On 17 November the coordinator asked about the form in the compiler's library, without holding the question against the text of P-178 (009679ec-dd9b). The merge landed on 17 and 18 November.

**What it has wrong**

1. **The end state of the queue.** "Two now ask only about types that P-178 does not cover" was true for seven minutes, from 01:48 to 01:55. The wording was the record worker's, and it is the very claim that the curator caught as wrong. Since 02:07 item 513 says that it is no question for the curator, and item 514 stands for review and not as an ask (commits 8c88eb436d, d78ae07e1d).
2. **The order of the file streams.** The account names P-164 after the promise that was not kept, as if it were a result. P-164 was written at 10:54 on 6 November, almost seven hours before the proposal of 17:41, and already held the sentence on the pair. What went wrong is that nobody brought it in line afterwards. The coordinator's own message (5f440e07-78b8) has the same mistake.
3. **"Nothing catches … a promised change of an item that nobody makes."** This held in November. Today the `coordinator` skill asks that a promise has a home before it is told, and a script lists promises that were not kept (`SKILL.md`, "What stands open has a home"; `references/analysis.md`, "Nothing is owed"). For a recap that says less than what was said, I found no rule: the word "recap" stands nowhere in the skill. The account should keep that half and date the other.

**What it has better than my page**

- "Method" shows why the third search found what two had missed: each message was read together with the passage that it answers. It gives the three briefs, what each asked, and what each could not see. I checked the figures against the scout's file (18 words, 14 occasions, 448, 708 and 76 messages), and they are right. I did not find the quoted words of the third brief at its source.
- It says that the sources do not settle whether 6 November was an agreement, and gives both readings. That is fairer than the coordinator's message of the night.
- "Matter" explains the two names to somebody who has never seen Fortress.

## Verdict

**Would somebody who was there find the days again?** Yes for the search, from the quoted question to the lost proposal. Only in part for the rest: the second answer, the questions about the skill's parts and the anger over the strings are missing, and the night looks calmer and tidier than it was.

**What would somebody with the like work do differently?** They would have a scout read answers together with what they answer, and would not conclude from a search of one side that nothing was agreed. They would check a recap against the message that it sums up. They would not learn from it to write a decision down at once, or to hold a worker's "still open" against POSITIONS before passing it on.

**Grade: 4.** The core is right, well explained and useful. The points under "wrong" and the first two under "lacks" need a few sentences each.

**What in its build brought this about.** The account is built round one fault, the weakened recap, and its title says so. What served that fault was told with care. What came after the finding was pressed into "done", a field that asks for results, so a delay became a time span and a passing state of the queue became the outcome. "Done" also draws on the coordinator's message of 01:51 (d0736b33-144b) for the queue, and not on the corrections that followed within a quarter of an hour.
