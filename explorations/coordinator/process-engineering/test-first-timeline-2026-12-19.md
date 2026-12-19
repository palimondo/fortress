# The curator's and the coordinator's words on test first, 2026-12-14 to 2026-12-19: a transcript scout's timeline

A Sonnet scout's answer, from the transcripts only, to the coordinator's question of 2026-12-19 about 08:5x UTC: the discussion of P-102's wording (2026-12-18), of the batch script's test-first wording (2026-12-18 and 12-19), and each time the curator called the coordinator on testing or checking by rote. Times are UTC. "C:" marks the coordinator.

All times are UTC, taken from the transcripts' own timestamps. Every curator quote is from his user turns, never from the record's account of him. The live transcript and `fortress-transcripts-blinded/.../fe616d40-….jsonl.parts/` (000–002) cover the whole window; the older `until-*` parts end before 2026-12-14. I fixed dictation slips and mark guesses with [?]. The one slip I fixed in the curator's words is in 12-16 00:17, "cargo cloud" → "cargo cult". Coordinator quotes are marked "C:".

======================================================================
1. P-102 "Test first" wording (2026-12-18)
======================================================================

**1a. 11:30:27 — the curator puts P-102 on the agenda.**
- He is answering C's 11:03 week-review report, which ended: "Left for you, because the fix would change one of your decisions: Whether P-102 is reworded by its reason. `narrow` and `widen`…".
- He wrote: "There was some question here that expired? Also: > P-193: my sentence "behaviour follows the type, never the representation" is cut. It waits as a principle candidate. I think this was referring to the representation, and I would agree with that statement. > P-190: my "why" sentence is cut, since you did not answer it. Ask again with context, maybe I agree? > Whether P-102 is reworded by its reason. Need more context. I dunno what P-102 states just by the handle. Same with all following points... that was just you foreshadowing the agenda for our review now?"

**1b. 11:37:26 — C's first P-102 ask.**
- First, at 11:36:54, he answered the P-190 ask with "2".
- C: "**Should P-102, "test first", be restated by its reason, so that a change no program can observe gets no new test?**"
- C said P-102 then read: "Every edit of source code in the original tree starts from a failing test."
- C cited his 16 December rulings: the unstable-output fix landed with no test ("the principle does not apply here"); "test first, seen failing" was dropped from K1 and from the rung table's K1–K5; and it was dropped from S, M1 and M2.
- Option 1: "Keep P-102 as it reads. Your rulings stand as exceptions for the cases they named, and each brief carves out its own case."
- Option 2: "Restate P-102 by its reason, in these words: 'A defect fixed in the original tree leaves a test in the suite that fails without the fix and passes with it; the worker sees it fail first. A change that no program can observe, such as a refactoring, a rename, a test moved or a property of the build, gets no new test: the check that already sees the change, such as the byte comparison, the suites or the build, is its proof, and the report names it in one line. A new check is added only for a named failure that nothing already catches.' The worker skill's rule then follows it."
- C added: "Option 1 keeps the letter you called a cargo cult… Option 2 states the rule as your rulings applied it… I recommend option 2."

**1c. 11:51:09 — the curator rejects option 2.**
- He wrote: "This is, yes, I understand we need to satisfy your lawyerly impulses, but the restatement in P102 is wrong. Go and have workers recover context and try to find a better formulation. This one was shit. You are cargo culting at test-driven development. The purpose was TDD. You start with the goal, observable test when needed. But there are cases where it doesn't apply, so you do not hang yourself on a tree by your balls because there is a TDD says test first. Like, you apply common sense, which you apparently lack."
- C answered at 11:51:29 and sent a worker through the transcripts for his words.

**1d. 13:07:58 — the curator asks for the formulations.**
- He wrote: "Okay, let's go through the formulations."
- At 12:36 and 12:44, C had said "P-102's three formulations are ready whenever you want them".

**1e. 13:08:11 — C puts three wordings.**
- C: "**Which wording should P-102, "test first", take?**"
- C quoted his words that set the rule: 17 September "This shit will be fucking test driven."; 20 November "Test first is not a dogmatic religion, but a pragmatic practice."; 18 November "If the tests pass, we should be fine"; 16 December "the principle does not apply here"; and that morning "You start with the goal, observable test when needed…".
- All three end with the same three kept sentences: spec/doc edits need no test; the test and the fix may land in one commit; the gate's three test runs must pass.
- Option 1, "Test-driven: start from the goal.": "Work on source code in the original tree starts from its goal, and a test observes the goal wherever a Fortress program can. Work meant to make a program do what it does not do yet, a repair or a feature, starts from a test in the suite that states the goal, written for it or already there: the worker says how the test will fail, sees it fail that way, makes the change and sees it pass, and the test stays in the suite. Work meant to leave every program as it is, such as a refactoring, goes ahead while the tests that cover what it touches keep passing; where no test covers it, a test of it comes first. A goal that no program can observe gets no test made up for it: the worker shows the goal met by what does observe it. Sense decides which of these a change is, not the rule's letter. … Why: the work is test driven, so each goal enters the suite before the code that meets it, and every later build checks it, as no one-off validation script does; test first is a pragmatic practice, not a dogmatic religion."
- Option 2, "Test first, a pragmatic practice.": "Work on source code in the original tree starts from its goal. Where a Fortress program can observe the goal, the test that observes it comes first: the worker writes it into the suite or finds it there, says how it will fail, sees it fail that way, then makes the change and sees it pass; the test stays in the suite. Where no program can observe the goal, no test is made up for it, and the worker says what shows the goal met. Sense decides where the practice applies, not the rule's letter. … Why: the work is test driven: the suite grows with each change and every later build checks it, as no one-off validation script does; test first is a pragmatic practice, not a dogmatic religion."
- Option 3, "The suite grows with the work.": "Each behaviour that work on source code in the original tree adds or repairs enters the suite as a test before the code that makes it pass, and stays there. The worker writes the goal as that test, or takes the one already in the suite, says how it will fail, sees it fail that way, then makes it pass. Work that adds or repairs no behaviour of a Fortress program writes no new test: the tests that cover what it touches keep passing, and where none covers it, one is added. No test is written that would observe nothing. … Why: the suite is the project's safety net and grows with the work; every later build runs it, as no one-off validation script runs again."
- C's weighing: option 1 names refactoring and is longest; option 2 is shortest and nearest his words; option 3 reads as a rule about the suite and "behaviour" could bring back the ritual test. "I recommend option 1."

**1f. 15:12:31 — the curator's answer.**
- It came after 2 h of silence on the ask; C reminded him at 13:33, 13:48 and 14:23 ("P-102's three formulations… still waiting on your choice").
- He wrote: "Option 2. Go for planning and launching batch 42"
- C at 15:13:29: P-102 now reads option 2, word for word (commit 7c67a775f1).

Context: on 12-17 00:05 and 00:08 the same rule was applied to the batch workflow's prompts. See item 3, entries 12-17.

======================================================================
2. The batch script's prompts (worker, skeptic, judge): test-first wording
======================================================================

**2a. 12-18 15:21:11 — C promises the draft.**
- C: "One thing it doesn't reach: the batch script's own prompts still ask every rung for a test seen failing first, and the skeptic checks that on every rung… Before run 2 is spliced, a worker will draft the changed prompt words, and you'll see the exact words before the script changes, as you asked on 17 December."
- That 17 December rule is his hold: "nothing changes in climb-batch-workflow.js until he has seen the exact words". It is in the 12-17 00:08 exchange (see 3).

**2b. 12-18 23:51:01 — C's ask and draft.** There was no curator message between 15:12 and this.
- C: "**Shall the batch script's prompts take the test-first wording that matches P-102, as drafted?**"
- Why it's needed: the script's prompts still ask every rung for a test seen failing first, and its skeptic checks that order on every rung. Run 2 holds K1 (a pure consolidation) and M1/M2 (test moves), whose skeptics would count the missing failing test as a defect.
- The draft is `explorations/coordinator/process-engineering/script-test-first-2026-12-18.md`. It changes 22 passages of the script's prompts and 9 of its manual, each shown as current and new words, plus 6 optional comments.
- In practice: a defect-fixing rung is unchanged apart from stating the goal first; the skeptic gains one check ("an observable goal left without a test is a defect"). A K1-type rung writes no test and reports the byte comparison as proof. One mechanical fix rides along (a rung with no test is no longer marked "not landed" on resume).
- Key worker passage: "Where no program can observe the goal, make up no test for it: say in REPORT.md what shows the goal met … Sense decides where this practice applies, not the rule's letter."
- Option 1: apply the whole draft, the six comments included, so the script and its manual say one thing. Option 2: apply the prompts and the manual, leave the six comments. Recommends 1.
- C also said "Run 2's planning goes on meanwhile. Only the splice of the script waits for your yes."
- 12-19 03:43:55 (C): "The patch check found three more passages in the script that still contradict P-102. Your yes covers exact words, so the worker is adding them to the draft before you read it."
- 12-19 03:51:09 (C) restated the ask and listed the three added passages. The ask stayed unanswered.
- 12-19 06:09:04 (C) repeated it once more, after his 06:08:31 "Hello."

**2c. 12-19 06:24:31 — the curator.**
- He wrote: "I skimmed the draft and it is not human readable. What are you trying to achieve there? What are the options? (Can't find them in the draft)"

**2d. 12-19 06:25:03 — C's replacement.**
- C: "You're right. The draft is written for applying the change, passage by passage with line numbers, not for reading. The options were only in my chat message. Here is the change in plain words."
- What it's for: the script's worker and skeptic prompts should say what P-102 now says.
- Worker: it already writes no test for a pure clean-up, rename or move. The change adds three things: it first states its goal; it judges by sense whether a program can observe it; where none can, its report says what shows the goal met.
- Skeptic: today any test that doesn't fail before the change counts as a defect, including a guard test that passes before and after on purpose (run 1's rung C had five, rung U was all such, run 2's K1 has three). After the change: the order is checked only for the test that observes the goal; a guard test that passes on both sides is no defect; an observable goal with no test becomes a defect.
- C: "I overstated the risk in my first ask. The worker prompt already spares a clean-up like K1. The real gap is the skeptic's check."
- Options: 1 = apply the change now with the six comments brought in line; 2 = same, leave the six comments; 3 = launch run 2 on the script as it is, apply option 1 after run 2. "I recommend option 1."

**2e. 12-19 06:29:06 — the curator's go.**
- He wrote: "Apply the whole change now and launch run 2"
- C at 06:30–06:32: applied (commit b052d72a28), spliced run 2's block (2350a5d511), and launched at 06:35.
- Follow-on: at 07:33–07:35 C reports a skill writer drafting a rule from his "not human readable" point (asks to open with what the change does and the options, passages after), and the rule waits for his yes.

======================================================================
3. Other times he called C on testing/checking by rote
======================================================================

**12-16 (the night cluster).** C's preceding message is quoted before each entry.

- **00:16:45** — C [00:11]: "fix the defect alone first, then run batch 42 … I lean towards the middle way."
  - Curator: "Well, then how about we probe and fix? Because I suspect, as you do, that this is probably not an isolated case. But like checking this in a probe should be easy. And then searching for the pattern that caused it shouldn't also be too big of an ask. And then we should probably just like fix it in place without high ceremony. Is that an option?"
  - C at 00:17:00 said yes, and its plan step 3 read: "Test first: a test that compiles twice and asserts identical bytes, seen failing, then the fix, then seen passing." It also said "the compact headers today were one worker, test first, straight onto main".

- **00:17:36** — C [00:17:00, the plan above].
  - Curator: "See, this is what worries me. Like, what was test first on switching one JVM option to use compact headers? What kind of cargo cult language is this?"
  - C at 00:17:49: "I used 'test first' as a badge of safety, not as information… that was ritual language."

- **00:22:17** — C [00:17:49]: "The proposal itself stands as I described it."
  - Curator: "I want to run the fix now, but again, the language around test first worries me: > Fix in place. Test first: a test that compiles twice and asserts identical bytes, seen failing, then the fix, then seen passing. The fix uses a fixed order at every site the search finds. The worker runs the suites the worker skill asks for, then commits and pushes to main. Like, do you understand what is the reason for the test first written in our principles? Does this apply here?"

- **00:27:06** — C [00:24:08]: "Yes, I understand the reason, and I've launched the fix with a brief built around it."
  - Curator: "Oh my fucking god. > The test, and why The project writes the test before the fix (P-102). The reason: the check stays in the suite for good, so a later change cannot silently bring the defect back, and seeing it fail first proves it detects the defect. Here that has two consequences you must design for: > • The defect depends on the identity-hash sequence, so a test that compiles twice in the same way can pass on the broken compiler by luck. The test must force different hash sequences (for example, two compile JVMs with different -XX:hashCode settings) so that on the unfixed compiler it fails reliably, every run. Show that: run it on the unfixed tree several times. > • A cold compile of the whole one library is too slow for a suite test. Once you know the cause, write the smallest program that reaches the same code path, and make the test compile that twice. Keep its run time small. > If you find a site that no small program can reach, say so in the report instead of writing a slow or flaky test. Stop the worker. You have briefed it with this bullshit instead of explaining it to me."

- **00:32:31** — C [00:27:44]: "Want me to run only that read-only probe…?"
  - Curator: "Yeah, that is more a sane response. Run the probe, find the cause and fix it. And then my main argument would be the principle does not apply here. Argue that case."

- **00:34:30** — C [00:33:22]: "The worker is running: it probes, finds the cause, and fixes it on a branch. It writes no test… The case that test first doesn't apply here: 1. Its own stated reason doesn't fit… 3. The permanent guard already exists, in the right place…"
  - Curator: "Why the fuck are you micromanaging the worker? Why are you telling it to compile something twice? This will take ages. Like, read the code, fix it, run it, then like find the pattern. Like, why are we waiting on a compile of whole library that takes minutes to fix something that can be found by analyzing the code, by reading"
  - The message is cut off at the end in the transcript.

- **00:38:15** — C [00:34:47].
  - Curator: "You argued very well against why test first simply doesn't apply here. That is the argument. And your honest counterpoint, what does it mean for us? Like you are pointing out that the byte comparison isn't running in a gate, but you are saying in point 3 permanent guard already exists. So which is it?"

- **00:42:27** — C [00:38:32]: "Point 3 overstated it. There's no permanent guard… the guard belongs inside the comparison".
  - Curator: "I don't think you are making a straight case. Like, you are describing a desirable property of the build. How would we test it? When is it needed? Like, we want to be refactoring the compiler's implementation and ensure that a refactoring is behavior preserving, and the measure for such refactoring that you devised is that the compiler's output is byte for byte identical from before and after. So, like, without me spelling it for you every step of the way, think and devise something sane."

- **00:45:05** — C [00:42:52]: "Compile the rung's new compiler output twice, once normally and once with the hash setting changed…"
  - Curator: "Oh my fucking god. You cargo culting piece of brain dead idiot. You're making your original argument, which you have overturned previously. You are boiling the ocean."

- **00:47:47** — C [00:45:13]: "So: fix it, show once that two compiles now match… No test, no gate step, no doubled compile."
  - Curator: "Okay, I'm losing patience. Give Fable the point in the transcript where we started discussing it. Have it read only our replies so that it doesn't waste context tokens on reading the tool calls. And tell me what it tells you. What is my point and where are you going in circles? Like, you do not understand test first. You do not understand how to create a proper gate for a property of the build. This is again Boris Cherny. Coding is solved my ass. Delusional Dario. The RSI and AGI are figments of your imagination. LLMs are a dead-end technology. This is the reason they understand nothing."

- **01:15:02** — C [01:12:46]: on K1, "It's the same issue as tonight. 'A test of the new function comes first and is seen failing.' That's the ritual again… drop the 'test first, seen failing' step from K1, and the 'JUnit first' column…".
  - He had pasted K1's text ("A test of the new function comes first and is seen failing…") at 01:12 with "Do you see an issue with this?".
  - Curator: "Okay. But the original, like, how many times have you heard me say you are cargo culting testing? Ask Fable. How? Would a sane response look like in these cases?"
  - C's Fable reader reported "about a dozen in two days", and C asked "Shall I drop the "test first, seen failing" step from batch 42's K1 and the "JUnit first" column from the rung table, and put the three-question rule on the held list for the skill writer?"

- **01:24:15** — Curator: "> Shall I drop the "test first, seen failing" step from batch 42's K1 and the "JUnit first" column from the rung table, and put the three-question rule on the held list for the skill writer? Yes"

- **01:34:18** — C [01:27 plan change for batch 42's piece B, saturating operators]: those 65 test lines "keep the prelude's swapped spelling and pass against the prelude as before. They get respelled when they move onto the one library."
  - Curator: "What it leaves for later: those 65 test lines keep the prelude's swapped spelling and pass against the prelude as before. They get respelled when they move onto the one library. That can't happen in this batch, because rungs in one batch can't build on each other's work. What can confuse: until then, the same symbol means opposite things depending on which library a program compiles against. That's already true today, since the prelude has always been backwards. This batch doesn't create it, and it ends when the prelude goes *** Do you find this sane? If you find this sane, please ask Fable about it. And don't be insane. Use common sense. What the actual fuck? Like, do you... Oh! Your lawyerly reading of rules without asking what the spirit of the law is instead of what the letter of the law is the reason why the RSI will never work. You brain dead fucking piece of shit. Idiot."
  - This is rule-letter-over-purpose, on tests that assert the prelude's wrong meaning, not "test first" itself. He did not use the word "cargo" here.

- **01:36:12** — C [01:34:40]: "piece B itself respells them…".
  - Curator: "Okay, but you are creating a problem for yourself that the same tests have different meaning depending on against which library they go. So you just fix it in the prelude. And the problem goes away, right? I'm pointing at the rule that tells you not to fix issues in prelude because it will get deleted. You are creating a problem for yourself by holding on to this rule. Its purpose was different."

- **01:38:04** — C [01:36:46].
  - Curator: "Yes, but again, the proper reasoning here is to say this piece of work is moving from prelude to the one library. So it needs to be correct. Therefore, we have to fix it."

- **01:41:19** — C [01:28 plan edit report]: "an Opus writer is removing the "test first, seen failing" step from K1 and the "JUnit first" entries from K1 to K5… It keeps the test-first steps of the other five pieces, because those change behaviour."
  - Curator: "> Batch 42's plan and the rung table: an Opus writer is removing the "test first, seen failing" step from K1 and the "JUnit first" entries from K1 to K5. In their place goes the byte comparison and the suites as the proof. It keeps the test-first steps of the other five pieces, because those change behaviour. I think I'm in the wall of text. Fairly remote. I'm scrolling up and checking things. Am I quoting something before we already resolved this? Or are you going back to testing cargo cult?"
  - C at 01:41:28: "Keeps the test-first steps of the other five" is the cargo cult again, for three of them. It proposed to drop the step from S, M1 and M2 too.

- **01:42:07** — C [01:41:28].
  - Curator: "But haven't you just few moments ago said that those will be removed? Are you again running in circles?"

- **01:42:34** — C [01:42:12], "No, I didn't say that…".
  - Curator: "No, but I am asking whether we didn't say that it should be removed, this JUnit cargo cult."

- **01:43:12** — C [01:42:40]: "Yes, we decided that, and it's done, but only for the clean-up pieces, K1 to K5…".
  - Curator: "I don't trust you. I don't trust you. I don't trust you. I don't trust you. I don't trust you."

**12-17 (the same rule, applied to the batch script's prompts).**

- **00:05:36** — This answers C's 12-16 23:34:47 ask.
  - C had found that the script's worker step 3 and skeptic prompt contradict the night's rules, and asked: "Shall I have a worker make those two edits to the batch workflow's prompts, with a review pass, before batch 42 launches?" Its fix was: "The worker's step 3: a test first only where it catches a concrete wrong outcome that nothing already catches. Otherwise, say what proves the change…", and "The skeptic: your three criteria stated outright for every rung… it drops 'a test not seen failing first' as an automatic defect."
  - Curator: "Well… *** [he quotes the 'The fix: two edits…' paragraph and the 'Shall I have a worker make those two edits…' question] *** I hesitate to give you such broad permissions. You are stupid clanker. I don't know how to deal with your lack of common sense here."
  - C at 00:05:55 gave the exact words and asked "May I put exactly these words into the batch workflow's worker and skeptic prompts?"

- **00:08:51** — Curator: "> May I put exactly these words into the batch workflow's worker and skeptic prompts? LGTM, with a small worry that the no slowdown rule might be too restrictive. Like, if it's necessary for correctness, okay, I was just worried about stuff like, I don't know, introducing some exponential algorithms for ordering things or checking exhaustively in nested loops where a map would do or similar things. Like, I don't want to be dogmatic and go into your lawyerish loops,"
  - The message ends in a trailing comma.
  - C at 00:09:32 built his worry into the speed criterion, put the words in, and pushed. This is the origin of the "exact words" rule that item 2 followed.

**12-18**

- **11:51:09** — already given in 1c ("You are cargo culting at test-driven development…").

**Other calls (benchmarking and checks, adjacent to testing).** He used "cargo cult" or "folklore" about measurement and check design, not about writing tests. All are by the same pattern: a form applied without its reason.

- **12-14 11:00:47** — C [10:58]: it had set "the protocol is now ten processes".
  - Curator: "Hello, test, test, test. I am now recognizing that we are designing a performance benchmark for this phase of Fortress development. So maybe we should be mindful about that and do it explicitly, because benchmarking a JVM with dynamic JIT is a lot different than running compiler benchmarking test suite for Swift. Like, you need to deal with warm up, make sure that all the compiler stages have kicked in, etc. And then you are judging the final result. We should probably be decompiling stuff to make sure where the gaps are. This is something that the probe worker will be doing when there is a regression or something, but like how to design the performance test suite using my principles from Swift doesn't translate here directly without addressing the JVM benchmarking specifics, and we don't need to reinvent the wheel. I believe like we should be building on the best practices, but still like in my experience there is a lot of folklore around benchmarking, so I don't want to just cargo cult here. I want to understand what we are doing and how, and it needs to be also written down."

- **12-14 14:13:24** — C [14:12]: "ten processes…".
  - Curator: "> least ten separate JVM processes Welcome to the performance cargo cult. Hell, no!"

- **12-14 15:42:19** — Curator, on the "i2 series": "…I am pointing out that proper system design can produce robust microbenchmark measurements on a contested machine and get a clean separation of signal from without without the folklore of "you need a silent machine, nothing can run beside it" and "you need to let it run for a long time and it will average out". There are all WRONG. And not how I do software/systems engineering."
  - The full message begins: "Since the 2 series artificially simulates a noisy machine, the i2c and i2d were running alongside other benchmarks that were probably messing with their cache or branch predictor and created a lot of averages noise. In i2a and i2b ones were lucky and the multimodal structure was still apparent. But I am not here to re-litigate with you my analysis of issues in the Swift benchmarking suite."

- **12-14 15:43:59** — Curator: "So have you corrected the records, or like you were writing something from my benchmarking stuff? How did you read everything about it? Is any stupid cargo cult still in our record, or have you corrected everything?"

- **12-14 18:05:39** — C [18:03]: the monitor's repeated pass is "probably needless insurance".
  - Curator: "I still don't get it. I assumed this check is like a binary. Either the checker reports an error on the file or it passes the type check. So we don't care on which error it dies. It either passes or it doesn't. And if that list changes, that's what matters for us. Did I miss something, or are you again doing some kind of cargo cult engineering?"
  - This is about a check, the repeated monitor pass, not a test.
  - At 17:22 (C [17:17] on the same repeat), he had said "I don't understand still what you are talking about. You have slipped into the strange Claudism register…" and asked whether the monitor's purpose is to run the compiled-path part of the suite and show that "the set is only improving between runs". At 18:31 he said "…I don't fucking care about the drift that you are focusing on. It brings us nothing, nowhere. You even proposing monitoring this was an error."

- **12-15 06:58:04** — C [06:53]: the remeasurement comparison to NumPy/Java.
  - Curator, in the middle of his message: "…we can remeasure them just once. Not I don't want to make a ritual of this. Just to confirm our numbers are correct…"
  - Read the first "Not" as "No" [?]. It is a dictation slip for "No, I don't want to make a ritual of this".

I found no other curator message in 12-14 to now with "cargo", "ritual", "folklore", "dogma", "religion", "badge" or "test first" about testing. The 12-17 and 12-18 mentions are the ones above.

Not found: I found no curator message with "badge" as a word of his. "Badge" is C's own word in 12-16 00:17:49 ("a badge of safety"). The curator's "What kind of … language is this?" and "do you understand what is the reason for the test first" are in 00:17:36 and 00:22:17 above.

**Window and tooling notes**
- The 1425 message (09:36) answering this task's own request is outside the question.
- The transcript's last timestamp is 2026-12-19T09:36:07Z, later than the "08:5x" you gave.
- Some user turns in the transcript are empty placeholders (phone prompts and check-in wake-ups); none carried curator text.
- The extractor and its dump are in `/tmp/claude-0/s/942566632896/scratchpad/` (m.pkl, p.py, v.py). The final message is the deliverable; no report file was written.