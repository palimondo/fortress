# The entries of POSITIONS and where each of them comes from, 20 to 22 October 2026

Times are UTC. The IDs are the messages on which a sentence stands.

## The days

**What brought it up (20 October).** Batch 20 had landed, and the coordinator brought its review items one by one. The first (review-queue item 31) asked whether `Vector` and `Matrix` may keep one bound, `MultiplicativeRing`, on their element type, although "your rule P-86" says "no blanket ring bound" (5991ebcf-a021, 9f0aa7d8-4d18). The curator could not follow three versions of the question, did not recognize P-86 as anything they had said, and asked for a scout to find where it came from (795d3fbd-01b6). They also asked for fresh writers of the same question, one of them blind (85818fdb-9d63, 1b3f4f92-88d7).
- The scout found that the curator's only word behind P-86 was "Yes." on 26 September, to carrying the checks of a review by Astra into the briefs of one batch. The coordinator wrote its own summary of one check into POSITIONS. On 29 September the entry went to the history as carried out, and on 30 September a bulk rewrite put it back as a standing rule, without a reason. By then its premise, that integers have no ring, was false (8be4ec00-2526).
- The writers who knew that the curator had not recognized the entry looked up its origin. The blind one built a neat question on the false premise. But it alone saw the live point that the summary had dropped: `gather` and `ravel` only copy, and the bound demands times of them (4a24a2fd-ee64).
- The curator put all batches on hold until the record was verified, and wanted the process tried out first (b178bc78-0cf3, 1920fbf4-8b46).

**Finding the method (21 October).** The curator asked whether the positions were really theirs, or whether agents' defaults were "interpreted as a gospel" (94851b1f-9fa9, b1c214fd-a587). What they corrected in the coordinator's plan became the method:
- Discuss the method before spending (081bc6ee-e864). Take the brief of the scout that had succeeded on P-86 (065d401b-9c3d); the coordinator took out of it what was special to P-86 and every hint of suspicion (eebde708-c9a1).
- Sonnet searches, Opus writes the scripts and judges (b1c214fd-a587, 21569cc7-a0c5). What a script can fetch, a script fetches, and a brief names an entry by its number (470a5278-5041).
- Scouts write their own reports (87923983-0904), which lie in an evidence folder with one line in the INDEX (b8391653-ab37).
- Before all entries are searched, show on the ten of the trial that the findings suffice to correct them (792a7013-9031). They sufficed for the classes, not for the new text: the writer also needed the whole message that the curator had answered, the queue item that already held a default, and the pointers to the entry (054c8010-10ca).
- A fair rewording of the intent, not the dictated words (3da710c6-ef7d).

**The trial** took ten entries, with P-86 as the known bad one and two, later three, as known good ones (5eab7895-8869, 0c4d1faa-506f). It caught P-86, and in seven of ten entries it found a part with no message of the curator's behind it (2d57393b-eaf6). Yet the curator's reading of the proposals changed the rules more than the checks did:
- P-150's "1.8 %" was a measured number in a decision, which all readers had passed, and P-148 lacked the curator's later loosening, which the scout had found and nobody used (47eb1a9d-e0b8, d9817389-b01c).
- A summary of the changes was not enough. They wanted each entry before and after (c5624340-392f).
- P-10, which they had first called garbage from its bold title alone, they kept once they read it whole (1b25ca4a-538d, 5e770d66-13f4). In P-88 they kept a sentence that had no source, because it was their wish (ecaa21a8-b17a). On P-66: "If the wording as it stood is also correct, then don't touch it" (061a51b0-d098). So came rule 0, change as little as possible, and rule 5, a sentence without a source stays and becomes a question.
- P-86 was struck and its live point moved to item 31 (4f0e379c-e149, b70b0755-1769). The curator rejected "add times to `gather`" as a solution; the probe was held.

**The full run** over the other 75 entries went overnight at their word (5d2bcdb3-9dab), in four Workflows side by side, and lived through a restart. Result: 50 entries to change, 25 kept, 16 questions, 1,100 quotes checked by script, 19.3M tokens (896f479f-3f57; `explorations/coordinator/positions-audit/full/RESULTS.md`). The page grouped the changes by type, so that one yes covers a group (b9400a62-8fe6). On P-45 the curator found "answer 9", a handle of a past conversation; 18 more entries had such handles (b0c6ee31-8255, d149cc81-5390).

**What came after (22 October).** The curator agreed with the content but could not re-approve entries whose wording stayed opaque to a cold reader (541bfa56-e676). So a second pass for clarity followed, tried on ten entries, and at 08:19 they approved both (5a89c027-142a). The audit's changes went in at `6b560762f`; the sources of kept entries went into the history by a new command, `record.py note` (9d9f8b81-359e); 20 open questions went to the review queue. The clarity pass was applied at 09:48 (1f5a781a-7dc0). It nearly doubled POSITIONS, and the curator asked whether "built" and "still to build" are positions at all (c8a9904c-6d8c). Those lines and the pointers to PLAN and the queue were deleted, by deletion only (e89152d5-a6c2, 68d62247-5071).
- A last cold read found agents' choices still inside six decisions. The old record rule had told the coordinator to write each decision's status into it, and so what a batch built got there (c8b10362-a8d7).
- The 24 proposals for this were put before the curator unsorted, with a long and wavering explanation of which way pointers go. They approved nothing at 16:28 (1d03c2c8-f706). Sorted by weight, only 3 of 24 fixed something false (c9bde7cd-d2f5).
- At 22:02 they named the fear behind all of it: their "off hand remarks turn into words of gospel when they enter POSITIONS", and none of that evening's answers was to be a decision (68b4b67f-a6f7). At 22:12 they had everything drafted applied, without a review (8ac43f89-6864), and approved two rules for the skill at 22:19: a worker's landed choice is a fact with a queue item, and a decision may point to a fact that it rests on (d182959d-df6a; `caaf4f13f`).

**What came of it.** Four entries were struck (P-86, P-18, P-16, P-123), and POSITIONS went from 85 to 81. The tools in `positions-audit/tools/` remain (`leads.py`, `quote.py`), and a workflow that can run again. Left open: item 31 with its probe, the held entries, nine defaults (items 268 to 276).

**What I would tell whoever takes over.**
1. An entry in the curator's name can be the coordinator's summary of a yes to one task. Before you put a question that leans on an entry, look up the message behind it and what it answered.
2. A bulk rewrite on a general go is where such entries arise and return.
3. A missing source doesn't make an entry wrong. Ask, and leave correct text alone.
4. A check of quotes shows that the words were said, not that they mean what the entry says. The curator found what readers and scripts had passed. Show the full text before and after, sorted by weight.
5. A strike can lose the one live point; move it first.

## The account held against the days

I read only this account. Where I say that something is missing, another account of these days may tell it, but this one doesn't point there.

**What it lacks or has wrong, weightiest first**

1. **It stops at the morning of 22 October, and its `open` is out of date by that evening.** It is dated to the 22nd.
   - It ends with entries that the curator could not approve again, because their wording was too compressed. It doesn't say that the clarity pass followed at once, that both were approved at 08:19 (5a89c027-142a), and that 65 of the 71 remaining entries were in the record by 09:48 (1f5a781a-7dc0). A reader months later takes POSITIONS to have stayed opaque.
   - It says that for new entries "there were only the rules" on one-time approvals and on the coordinator's proposals. At 22:19 the curator approved a third: a choice that a worker landed is a fact with a queue item, not a decision (d182959d-df6a, `caaf4f13f`). That rule meets the very fault for which the account's step 4 has a class.
   - The curator's own summing up is missing: "off hand remarks turn into words of gospel when they enter POSITIONS", and none of that evening's answers was to be a decision (68b4b67f-a6f7). For whoever writes down the curator's answers, this matters more than any count.

2. **`why` explains P-86 but not the kind of fault, and one sentence claims too much.**
   - It says that the ten entries of the trial "bore out" that bulk rewriting is the cause, since six of them were last worded on 13 October. That is only where the wording dates from. The faults in P-148, P-150 and P-151 lie in entries outside those six, and the coordinator had put them in while recording a decision: a gloss, a measured number, a condition left out. The GCD example in P-66 was the coordinator's too, added seconds before it wrote the entry (8ce2cdc5-72cf). Of the parts without a source, the trial traces the one in P-10 to the bulk rewrite. (`positions-audit/trial/evidence/RESULTS.md` and `judgement.md`.)
   - The second cause is not there: until 22 October the record rule told the coordinator to write each decision's status into its entry, and so what batches built and chose came to stand inside the curator's decisions (c8b10362-a8d7). Sixteen of the 50 changes, the defaults and the lines on status and counts, are mostly of this kind.
   - So a reader guards against bulk rewrites and goes on adding a gloss or a status while recording a decision.

3. **It never says what became of P-86.** The strike stands only in the line of commits. That the live reason (copying needs less than computing) first moved to review-queue item 31, that the curator rejected "add times" as the answer, and that a probe was held, is told nowhere (4f0e379c-e149, b70b0755-1769). Somebody who was there misses the end of the matter that stopped all batches. Somebody who was not there misses a step of the method: before a strike, move what is still true. Step 5 just says "struck".

4. **It lets the checks look stronger than they were.** `worked` gives 1,100 exact quotes. It doesn't say that quotes prove only that words were said.
   - P-150's "1.8 %" and the outdated P-148 passed the scout, the judge, the writer and the check against the curator's words. The curator caught the number, and that led to the rules on measured numbers and on later words (47eb1a9d-e0b8, d9817389-b01c). Step 5 has both rules but not where they came from.
   - P-150 and P-66 were two of the three entries chosen as surely good. The account says only that "two entries without a mark" had a mistake.
   - The curator also had to ask for the texts before and after, since the page at first held only a summary (c5624340-392f). Step 7 leaves this out. A reader could run the workflow and put a summary before the curator again.

5. **It leaves out why the scouts are not told of a suspicion.** The three writers of 20 October showed the reason: the one who got the coordinator's framing built a clean question on a false premise, and those who knew of the curator's doubt looked up the source (8be4ec00-2526, eebde708-c9a1). The brief also left the suspicion out so that the good entries could show false alarms. With no reason given, the rule is easily dropped.

6. **Small things.**
   - "The other 25 stayed as they were" is not exact. A seventh group struck handles of past conversations ("answer 9") from 19 entries, two of the 25 among them, so 52 changed. The curator found the first one by reading (b0c6ee31-8255), and the rule that came of it, no handles in an entry, is missing.
   - The approval at 08:19 is told as the coordinator's reading of a general yes. That is careful and right, but at 08:28 the curator added that only the open questions go to the review list (0c3ecbc1-4b4c).
   - `from` names neither 8be4ec00-2526 nor 4a24a2fd-ee64, the two messages that hold the evidence on P-86's origin.

**What is not of this matter:** hardly anything. The number of agents that one Workflow may run and what the token count includes help only somebody who runs it again.

**What it has better than my page**
- The method in seven steps, in the order in which one would do it again, with the place of the scripts, briefs and README. My page tells how the method was found, and one could not work from it.
- How the search was turned into scripts: 148 calls, of which 53 served and 43 found something, and the trap that a search for phrases misses a commit which only dropped lines.
- The seven classes, and what happens to each. The counts of the 50 changes by kind.
- Why all 75 were traced and not only the 46 with a mark.
- It says plainly that the yes was to the changes as a whole and not to each text.
- Its facts are right wherever I checked them, except as said above: times, counts, commits and workers.

## The three things

**Would somebody who was there find the days again?** The 21st and its night, yes, and well. The 20th only as a cause: the three failed explanations and the three writers are gone. The 22nd, no: it breaks off in the morning, before the audit's result was rewritten and before the curator said what they feared.

**What would somebody with the like work do differently because of it?** They would run the existing workflow and not invent one, try it on ten entries and try the correcting too, fetch by script, and leave correct text alone. That is much. They would not learn to look up the source of an entry before leaning on it in a question, to move the live part before a strike, to keep status and their own gloss out of a decision while writing it down, or to show the curator whole texts because the checks don't catch everything.

**Grade: 3.** The method alone would earn a 4. The end that is out of date and the one-sided cause pull it down.

**What in the way it is built brought this about**
- It is cut to phase 57 and to the audit as a tool. What the audit led to on the same day lies past the cut, and `open` was written as of the cut, without a word on what came next.
- `method` takes about a third of the text and tells the finished procedure as if it had been planned so. The curator's corrections, from which most of its rules came, turned into rules without their occasion. Only rule 0 kept its story.
- `why` rests on what the coordinator said on the 21st, when it knew only P-86. What the trial and the 22nd showed about the causes was not carried back into it.
- P-86 is split over `matter`, `wrong`, `why` and `worked`, and no field asks how the case that opened the episode ended.
