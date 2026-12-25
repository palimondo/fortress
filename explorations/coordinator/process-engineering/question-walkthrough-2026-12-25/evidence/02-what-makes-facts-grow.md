<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: What generates the facts, at what rate and size, what is the cause, what purpose do they serve, which remedies were tried, what was expected of them, did they work? The report as a copy of the coordinating session gave it, without the pointers to local files, then its working notes. -->

**Later corrected by 04: the share of the work outside the batches is 35 %, not 43 %, and that of the batches 57 %.**

## The report

Task: what I'd need to know to judge "the landing never worked, FACTS grew from 277K to 955K", with the specific questions answered. Read-only, no commits. Counts and sources: the working notes below.

**1. What purpose does it serve?**
- His words: a fact holds what differs from what a model would assume.
- Our instruction to every rung asks for something else: "The FACTS entry that the change earns" (`batch-roles/rung.md:37`). That is one entry for each change, not for each surprise.

**2. What generates the facts?** Since 4 December there were 231 new ones, and 204 still stand.
- Batches' code commits: 109 new, 49 % of the growth.
- Probes, reviews and my own filings: 106 new, 43 %.
- The landing itself: 16 new, 7 %.

**3. At what rate and size?**

| | 13 Oct to 24 Nov | 4 to 25 Dec |
|---|---|---|
| Rungs landed per day | 3 | 5.5 |
| Characters per day | 6K, without the clarity rewrite | 25K |
| New fact, median length at birth | 1.2K | 1.5K |

So about twice the work and four times the growth. Per rung it has fallen again since early December (5.7K, 4.1K, 3.2K; 2K in November).

**4. What is causing it?**
- Facts come in and don't go out. 422 ledger rows were closed as fixed since 4 December. Of the 332 facts that stood then, three are gone, two of them because they were rules of work. 180 got longer, 32 shorter.
- Nobody has the job of asking whether a fact should go in at all. The batch's record writer asks only which sentences stay.

**5. Which remedies, what did we expect, did they work?**
- **27 Sept, consolidate before each batch:** hardly ever done (14K cut against 193K added, 13 October to 2 November).
- **2 Oct, a rung's fact gets a few hundred bytes:** the only one where facts come in. 310K became 218K. It then grew about 19K in five days, and 46K in the two days after the rule fell out of the script. That fits, but proves no cause.
- **13 Oct, the great cut:** to 90K, and decisions stayed as good. Its rule never reached the batch script, and by 2 November the file was at 269K.
- **22 Oct, clarity:** he accepted that growth.
- **2 Nov, the landing:** he expected October's practice after every batch. It was built to bring the record in line instead. Sixteen runs: +5K.
- **4 Dec, his removal rule at each landing:** I promised "stays lean". Since then the landings took out 82K and put in 118K.
- **24 Dec, the batch's own writer:** new facts are about as long as before (median 1.4K), and in batch 45 it took 15 and refused one.

**What this says about the trigger**
- "Never worked" is true of the outcome, but the landing stands at the exit and sees only what a batch touched. Over 90 % of the growth comes in before it. All remedies but the one of 2 October worked on wording or on the exit.
- Is it normal? Twice the work would explain about twice the growth. The rest it doesn't explain.

**Still open:** do the new facts serve the purpose? I drew 14 of the 204 at random. By my own sorting, 6 are measurements on trial builds, 5 say how something we built works, and 3 hold something a model would get wrong. That is too few to rest on, and one reader's view.

**Two corrections to what I told him today**
- "Still as long as the workers first wrote them" is wrong. The new facts grew by a fifth after they were written, and since 24 December a trained writer words them at nearly the same length.
- The report section for facts can't be left out, but it may say "none".

## Working notes

Counts: `growth.py report dec` (d5fba17b2f of 12-04 15:05 to HEAD of 12-25), the dump in `dec/`. Older numbers: postmortem-2026-11-24-record-regrowth/REPORT.md, record-consolidations-2026-12-23/REPORT.md, consolidation/premises.md, consolidation/readers.md.
- Size: 90K (10-13), 269K (11-02), 427K (11-24), 433K (12-04), 957K (12-25). Entries 157, 242, 339, 332, 533.
- 12-04 to 12-25, net +524K: code commits +257K (109 new entries), probes, reviews and own filings +225K (106), landings +36K (16 new; in by growth 98K, cut 43K, removed 39K), batches' gather and gate +5K.
- 231 entries born, 204 stand (128 rest on a rung's report, 43 on a probe's, 31 on a review or design). 30 entries left, 27 of them born after 12-04. Of the 332 that stood on 12-04, F-17, F-112, F-162 are gone; 180 are longer, 32 shorter.
- Ledger rows FIXED: 488 to 910 in the same time.
- Rungs landed: 125 from 10-14 to 11-24, 117 from 12-04 on.
- 2 October: 310K to 218K by hand (d4ddb06c4e), rule "a few hundred bytes" in the batch script until 10-08; 228K (10-03), 247K (10-08), 294K (10-10).
- Instruction for a rung: batch-roles/rung.md:37, "The FACTS entry that the change earns". batch-roles/record.md, "The pass over FACTS": asks of each sentence whether it stays, of no entry whether it goes in.
- Random sample of 14 of the 204 (seed 46), sorted by one reader: measurements on scratch builds F-514 F-500 F-536 F-498 F-497 F-512; how something that we built works F-562 F-648 F-654 F-653 F-655; what a model would get wrong F-613 F-470 F-631.
