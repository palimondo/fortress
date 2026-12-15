<!-- A review of the revival page, explorations/coordinator/process-engineering/revival-story.md and its rendered revival-story.html, through the lens of the curator's framing of 2026-12-15 that the plan's phases interleave (the switch-over finished in spirit, phase 5 reached, phase 6 live), widened at his word to bring the page's account of what happened up to that day: what the lens found, what changed, and what was left. -->

# The revival page reviewed for the interleaved phases, 2026-12-15

The page was last brought up to date on 23 November, at batch 35b (its section 4, as it stood at `21ef3af707`). The curator's framing of the morning of 2026-12-15 (the boot note at `47f873d518`): the switch-over, phase 4, is finished in spirit, not in letter, since microGPT's three programs compile and run against the one library (F-491); phase 5 is reached; phase 6 is the live phase; and phases 4, 5 and 6 interleave inside one batch since his decisions of 2026-11-17 (review-queue item 512), 2026-12-13 (item 634) and 2026-12-14 (the switch-over's rungs as filler). PLAN states the same since its restatement of 2026-12-15 ("The phases", its bullets "States." and "Interleaved."). His widening, relayed by the coordinator: "The revival page also needs update in the content where it describes what happened in the project. Not just the update of the status part."

Both files were changed together, word for word the same text; the HTML's masthead date moved to 15 December. The block "Where it stands" is the script's (`tools/revival-page/update.py`), rewritten in its new form by the script's run for climb batch 41.

## 1. What the lens found

1. **Section 3, "Components and the plan", presented the phases as a sequence.** Its list read as the order of the work, and item 5 still gave phase 5 "the design of its arrays", which PLAN moved to phase 6's representation program on 2026-12-14 (P-192, P-191). Nothing said that the phases overlap.
2. **Section 4's opening assumed that phases end one after another**: "The rest of the page changes when a phase ends".
3. **The block named one phase**: "4 of 6, which ends with the switch-over, since 30 October". Its "microGPT on the compiler" was false since batch 41: "the three programs stop at names that only the library declares, until the switch-over", a fixed string beside the gate's three `# microgpt-compiled VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS` lines (`compile-ladder/climb-batch-41/gate/summary.txt:175-181`; the widget handover's finding 2). Its "Next" fell back on P-33's headline, "the rest of the switch-over takes microGPT's slice first", which the slice's milestone has passed. The script could not have corrected these: it stopped on PLAN as it stood since 2026-12-14 (Defects, in the worker's report).
4. **Section 5 stopped at 23 November and spoke of it in the present**: the heading "Phase 4, from 30 October: before the switch-over, 18 batches so far", and "microGPT itself doesn't compile yet". Batches 36 to 41, the compiled ladder, C5, decision D, the three programs compiled, the speed and the representation program were missing.
5. **Section 1 and the glossary counted two programs** ("microGPT is two programs"; "in two Fortress programs"), and the quick check ran "under the interpreter" only, in the glossary and in section 3. C5 joined the check on 2026-12-08, and the commit stage runs the three checks compiled since batch 41 (F-491).

## 2. What changed

- **Glossary.** microGPT "in three Fortress programs"; phase "one of the six parts of the curator's plan, which can run at the same time"; quick check "short run of microGPT's programs, under the interpreter and compiled"; a new entry, unboxed, for section 5's phase 6.
- **Section 1.** "microGPT is three programs", and one sentence on C5.
- **Section 3.** The list introduced "as the plan now gives them"; item 5 without the array design and with "the code generator's gaps on its path"; item 6 "with unboxed numbers and arrays"; one new paragraph: the phases began as a sequence, overlap since 17 November, and a phase is done when its goal is reached even while some of its tasks ride later batches. The quick check: three programs, under the interpreter and, since batch 41, compiled.
- **Section 4.** Its opening: the page "changes as the story moves on", brought up to date on 15 December, after batch 41. The block in its new form (below).
- **Section 5.** Phase 4's heading dated "30 October to 23 November ... 18 batches", and its last sentence put in the past ("On 23 November microGPT itself didn't compile yet"). Two new subsections: "Phases 4 and 5 together, 24 November to 12 December: microGPT compiles, 14 batches" (the defects of batches 36 to 38c; the compiled ladder, 8 then 45 of 53 programs; C5; decision D; batch 41's three programs compiled, 7 of 7, and the full checks 40 of 40; the switch-over finished in spirit and what remains of it as filler), and "Phase 6, from 13 December: making it fast" (150 to 200 times Java on batch 40b's tree, F-488; 10.81 and 10.05 ms against 0.113 ms after batch 41, F-508 and F-355; boxes and the array store about a third of the step, F-489; P-190, P-191 and P-192 in plain words, `CC64` the test; the design and its 30 to 37 tasks in at most ten batches, none run yet).

The block's new form, as the script writes it:

```
**Where it stands, at the landing of batch 41 on 12 December 2026**

- **Phase:** 6 of 6, microGPT fast, is active; so is 4, the switch-over, finished in spirit, its last steps riding phase 6's batches; phases 1 to 3 and 5 are done. Since 17 November one batch can carry work of phases 4, 5 and 6.
- **Checker count:** 0.
- **Distance:** 0, under one reading that landed at its default (section 5, phase 3).
- **Native bindings that both implementations can call:** 377 of 405.
- **microGPT under the interpreter:** the flat program, the APL program and the Fable form of C5 pass the quick check.
- **microGPT on the compiler:** compiled against the library, the flat program, the APL program and the Fable form of C5 pass the quick check.
- **Speed:** compiled, a training step takes 10.81 ms for the flat program and 10.05 ms for C5 at one thread, against 0.113 ms in plain Java: about 96 and 89 times as long, measured at batch 41.
- **Next:** no batch is planned yet; the next is the first batch of phase 6's representation program, B0, once the curator launches it.
```

Length: the Markdown text went from 4,766 to 5,446 words (`wc -w`), section 5 from 1,783 to 2,286; the new subsections add what landed after 23 November and retell nothing that the page told before.

## 3. What was left

- **Section 6, "The changes by area"**, stays dated "to batch 35b": the changes of batches 36 to 41 by area are not added, since the widening asks for what happened and section 5 now tells it; adding them would pass the length the page keeps.
- **Section 5's numbers of 23 November** stay as they were then, dated by the section's headings: "Of the library's 401 bindings, 373 now do" beside the block's 377 of 405, and "a program compiled against it runs, so far one that prints a line".
- **Phase 5's open problem** in section 3, the compiler instantiating generic code at run time by the POPL 2019 paper's rule, stays: it is still phase 5's open line in PLAN (the compiled dispatcher that receives the call's static return type, R-538), though the block counts phase 5 as done by its goal.
- **The interleaving's date.** The page says, as PLAN and the curator's framing do, that since 17 November one batch can carry work of phases 4, 5 and 6. `record-growth/rungs.csv` (`f55fd7e85d`) classifies some earlier batches as mixed too: batch 28 (phases 4 and 3), batch 30 (4 and 6), and batch 32, of 16 November, with phase 5's rungs (`rungs-classification.md`, "Counts per phase"). The page states the rule his decision set, not the first mixed batch; whether the page should say "mostly since 17 November" is his to say.
- **The widget's old reads.** The block's Phase bullet no longer reads "N of M ... since D Month", which the widget parsed before the state file (`fortress-widget-handover-2026-12-15.md`, "Until the state file exists"); by the coordinator's word the widget moves to `docs/revival-story/state.json`, written by the same run.
- **The artifact** is not republished here; the coordinator republishes it by its URL after the landing.
