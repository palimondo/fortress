# What reports 4, 5 and 6 are made of

A worker's description of the three reports by kind of content, lifetime and size, written without their substance, for a session that had not read them.

Sizes are script-counted; other shares are my per-block judgment, rounded to 5. Nothing was changed.

## Report 4 (2,510 words)

| Measure | Result |
|---|---|
| Sections | verdict on two rival claims 270; what the design says 500; first execution path (source reading, program, output) 385; second path (failed attempts, programs, output) 610; the recommended alternative, with exemplars 375; requested replacement text 70; run log and limits 170; extra findings 115 |
| Kinds | design claim 25; program 15; behaviour claim 15; answer 15; run 10; pointer 5; by-catch 5; framing 5; narrative <5; limit <5; advice 0 |
| Lifetime | lasting 30; until code changes 45 (programs counted here, as reproducers); dated 15; asker only 10 |
| Fate | 17 findings: write nothing 8 (already recorded by its own account, or restating the specification); area sheet 3; exemplar index 2; test 2 (one with a known-failures line); Fortress card 1; code comment 1; decision record 0; map proposal 0. About 80% of words end nowhere |

Nowhere: cited specification passages behind the design claim; most programs and all output; error messages from attempts that failed for unrelated reasons; the adjudication between the claims; cross-checks against the record; the unverified list and side-effect audit.

Reuse: design claims with citations, for implementing or ruling on the construct (by construct or specification section); reproducers with expected numbers; by-catch (by error message). Never reread: adjudication, side-effect audit. Only here: negative searches, dead-end attempts, the unverified list, that day's output.

Overlap: about 30% (10% record entries it cites, 20% specification text); its central behaviour claim also re-proves something it says is recorded.

## Report 5 (2,440 words)

| Measure | Result |
|---|---|
| Sections | verdict and tally 120; element-by-element comparison 1,185; elaboration of six elements 420; inventory of what the present system has with no counterpart 285; diagnosis against two stated problems, ending in a proposal 420 |
| Kinds | arrangement claim (added: what the project's rules, files and tools are today) 40; answer, including comparative judgments 30; pointer 15; measurement of the record (added) 5; framing 5; advice <5; others 0 |
| Lifetime | lasting 0; until the project's rules change 55; dated 10; asker only 35 |
| Fate | about 45 findings: write nothing 30 (each cites where the rule is already written); decision record 4; map proposal 3; area sheet 3; no destination 5 (the rule's areas do not cover the working arrangement); others 0. About 90% nowhere |

Nowhere: the mapping between the two designs; the pointers; that day's counts; quoted statements showing an apparent defect was a choice; the inventory; the causal diagnosis.

Reuse: a later process-design question would want the concept-to-rule-location map (by concept or rule file) and the counts as a dated baseline. Verdict labels would not be reread. Only here: the cross-mapping and diagnosis; the rest is quoted or regenerable.

Overlap: about 55%.

## Report 6 (1,460 words)

| Measure | Result |
|---|---|
| Sections | answer with the conditions that would reverse it 220; scope (which programs, how run) 120; site-by-site audit table plus library reading 400; explanation with three alternatives ruled out 340; runs and timings 210; not verified 165 |
| Kinds | behaviour claim 35; run 15; argument ruling out alternatives (added) 10; limit 10; advice 10; answer 5; pointer 5; framing 5; narrative <5; program, design claim, by-catch 0 |
| Lifetime | lasting 0; until code changes 60; dated 25; asker only 15 |
| Fate | 11 findings: area sheet 4; write nothing 4; decision record 1; test 1 (passing); code comment 1. About 75% nowhere |

Nowhere: the per-site rows showing the audit was complete; the ruling-out reasoning; commands and output; the unverified list; reconciliation with an earlier report and audit.

Reuse: the invariant and site table, for anyone changing those kernels or adding loops (by file path, function or construct); the reversal conditions (by plan item); timings (by date). Nobody rereads the commands. Only here: the negative audit result, since an absence cannot be read from code without redoing the audit, and the ruled-out explanations.

Overlap: about 30% (it redoes an earlier audit for one of two programs).

## Across the three

Such a report is a worker's answer to one question: verdict first, then evidence in the order of the question's numbered points, with claims tied to file-and-line or record citations. Report 4 is an experiment (a quarter programs and output), 5 a desk comparison with no runs, method or limits, 6 an audit that argues an absence and states what would reverse it. In all three the answer is 5-30% of the words and the rest evidence; sentences mix lasting, perishable and dated content unmarked; organization follows the brief, not the subject.

At 3,400, facts would be hard to find or easy to contradict because they are filed under the question asked, so by-catch sits under unrelated titles; citations use row and line numbers, which one report notes had gone stale in a predecessor; the same claim recurs at slightly different scope, so correcting one leaves the others; nothing marks a claim superseded.

Keep whole: negative results and evidence chains (searches that found nothing, alternatives ruled out, what was not verified, the exact program and output) exist nowhere in code, tests or git, and they let a reader judge a summary.

Do not load: 45-60% of each is true only until code or rules change and 10-25% is already history, unmarked, so a working agent would read stale claims as current, at 2,000-3,500 tokens apiece.
