<!-- Evidence of WALKTHROUGH.md, 25 December 2026. The question: Was the record landing ever built to keep the record small, and what became of the remedy that came after? The report as a copy of the coordinating session gave it, without the pointers to local files. -->

**Later corrected: "four facts removed" counts whole entries; the size alone was taken here as proof that the rule failed, which the curator set aside (WALKTHROUGH.md, question 3).**

## The report

Task: apply the curator's way of asking from the trigger "never worked" on, one question at a time, and bring back where it leads. This was read-only and there are no commits.

**The chain**

1. **Was the landing ever built to keep the record small?** At first, no.
   - He ordered it for that on 20 October. On 24 November he said: "That was its whole fucking purpose."
   - The design note of 2 November gives consolidation to another tool and says the landing "does not do its job". The question that he answered "Yes to all eight" didn't tell him that.
   - Source: `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, 8.1 and Part 3.

2. **What was built after he said it again?** His removal rule, at every landing, since 4 December.
   - The rule: a claim goes if it changes nothing for the coordinator and workers. My ask promised: "FACTS stays lean between consolidations." He answered "1" (`6555607d-cfac`, `a434c1ab-e084`).

3. **Did it work?** No.
   - FACTS went from 429K characters and 331 facts on 4 December to 958K and 533 today.
   - By my count of the history file, 230 facts were added since then and 25 were merged. The landings removed 4, each because another entry or a ledger row held its content.
   - No landing ever removed a whole fact because it changes nothing for anybody. Single sentences were cut.

4. **Why couldn't it?** Partly read, partly my inference.
   - The rule asks each fact alone whether somebody would act otherwise without it. The hand-over already asks the fact's author for exactly that answer, so there is always one. The phrase "the choice a later worker would get wrong" stands 72 times in FACTS.
   - A landing also asks this only of the facts that its batch touched.

5. **Who noticed that it didn't work?** Nobody told him, though I had announced the test.
   - On 5 December he asked whether the clean-up was paying off. I answered that his rule "is what should make each fix shrink FACTS. Batch 38's landing is the first real test of that" (`f1f3470b-63c2`, `7c170d41-9006`).
   - That landing's report came on 7 December: +1,764 characters, 335 facts before and after. The test had failed. I found no message of mine that says so.
   - Of the 14 landing reports since then whose numbers I could read, 10 show growth. Reading that report is my job after each landing.
   - On 18 December he asked what made my start grow. I told him that there were "92 more facts", and didn't mention the rule (`12398d74-6bfe`).
   - November was the same: a tool showed me the list of long facts growing from 228 to 285, and I did nothing.

**Where it leads**

My sentence this morning gave him as news what he had said himself on 24 November. It also left out that a remedy had been promised on 4 December and had failed its first test on 7 December. So the trigger isn't the file's size, nor only that it grows back. I promise a remedy, name its test, and don't look at the result.

**The question that follows from this answer:** of the remedies I've announced to him, how many did I check afterwards against what they were for? The newest is the batch's own record writer, since 24 December. In its latest batch it took in 15 facts and refused one (`consolidation/premises.md`, Step 1).

**How sure this is**
- "I found no message" rests on word searches of my messages from 6 to 25 December, not on reading them all.
- The removal count comes from the provenance lines in `FACTS-history.md`.
- Point 4 is the weakest link. Nobody has tested whether the question itself is at fault, or how the landing applies it.
