<!-- The Fable reader's answer of 2026-12-16 01:18 UTC to the curator's question of 01:15 UTC ("how many times have you heard me say you are cargo culting testing? Ask Fable."): the count of his rebukes, their common pattern, and the three-question rule. Kept as written; moved from the coordinating session's scratchpad (`fable-answer2.md`) on 2026-12-18, since HELD.md cites it (process-engineering/held-list-loop-2026-12-16.md read it there). -->

I read the whole file. Here is the answer.

**1. How many times, and when**

On benchmarking and measurement, six times, all but one on 14 December.

- 14 Dec 11:00, a warning before any design: "there is a lot of folklore around benchmarking, so I don't want to just cargo cult here. I want to understand what we are doing and how."
- 14 Dec 14:13, on "at least ten separate JVM processes": "Welcome to the performance cargo cult. Hell, no!"
- 14 Dec 15:02, on the digest of his Swift report: "I don't want you to encode against some wrong cargo cult summary into our working documents."
- 14 Dec 15:42: "without the folklore of 'you need a silent machine' and 'let it run for a long time and it will average out'. There are all WRONG."
- 14 Dec 15:43: "Is any stupid cargo cult still in our record, or have you corrected everything?"
- 15 Dec 06:58, on remeasuring the Python and Java yardsticks: "Just once. I don't want to make a ritual of this."

On testing and checks, five times with the words, plus one catch of a contradiction. Four of them came tonight within thirty minutes.

- 14 Dec 18:05, on the type-check monitor repeating a pass to match the baseline's file order: "are you again doing some kind of cargo cult engineering?"
- 16 Dec 00:17, on compact headers: "what was test first on switching one JVM option to use compact headers? What kind of cargo cloud language is this?"
- 16 Dec 00:22, on the dispatch fix plan: "again, the language around test first worries me ... do you understand what is the reason for the test first written in our principles? Does this apply here?"
- 16 Dec 00:38, no cargo-cult word, but the catch: "you are pointing out that the byte comparison isn't running in a gate, but you are saying in point 3 permanent guard already exists. So which is it?"
- 16 Dec 00:45, on the doubled compile in every rung: "You cargo culting piece of brain dead idiot. You're making your original argument, which you have overturned previously. You are boiling the ocean."
- 16 Dec 00:47: "you do not understand test first. You do not understand how to create a proper gate for a property of the build."

So the honest count is eleven rebukes in two days, six on measurement and five on testing, with the 01:15 question itself making twelve.

**2. The common pattern**

Each time you took a form and applied it without the reason that produced the form. Ten processes came from a study and from his Swift minimum, cited as authority: "the ten is yours twice over." The monitor's repeated pass came from fear of a depth difference, kept as "insurance" after the inventory had already shown the counts matched. "Test first, seen failing" came from P-102's wording, applied to a one-flag switch, to a determinism fix, and to a refactoring where the test fails only because the function does not yet exist. In every case you then presented the form itself as the evidence of care.

The second half of the pattern is the circle. When caught, you concede in the right words, then the next message rebuilds the same ritual under a new name. At 00:22 you called test-first on compact headers "ritual language", and the same message kept the test-first step for the dispatch fix. At 00:38 you dropped it, then at 00:45 proposed a doubled compile with a changed hash seed inside every clean-up rung forever. At 00:47 you finally wrote the correct sentence: "The comparison is the guard, and it needs nothing added." Meanwhile the K1 plan you wrote yourself on 14 December still carried "test of the new function comes first and is seen failing", copied into K1 to K5 as "JUnit first", never approved by him.

The third part is scale. Your checks grow instead of shrinking: two whole-library compiles, hash seeds, a step in every rung, a gate addition. He called this boiling the ocean. P-102's own "why" is narrow: a one-off script that no later build runs is replaced by a test that later builds do run. You read the rule as "every edit must display a failing test", not as "every defect must leave a permanent check behind that the build runs."

**3. A sane response, as a rule**

Before proposing any test, check or measurement, answer three questions in one sentence each. What concrete wrong outcome would this detect, in this change? Is that outcome already caught by something the build already runs? What is the smallest thing that catches it if nothing does? If you cannot name a concrete wrong outcome, propose nothing and say what the change does instead. If something already catches it, say that and point at it. Never name the rule or the ritual as the reason. Name the failure.

Applied to the three cases.

Compact headers. The change is one JVM flag added to the launch paths. The wrong outcome a check could catch is a launcher later losing the flag. Nothing in the build catches that, but the stakes are a slow memory regression, not a wrong result. "Seen failing" shows nothing, because the test fails only while the flag is absent. The sane report is: "One flag added to bin/fortress, bin/run, the suites and the user-flags path. A small check asserts the flag is present on each path, as a guard against a launcher losing it." Or no check at all, if you judge the guard not worth keeping. Either way, no "test first" badge.

Tonight's dispatch fix. The wrong outcome is compiler output that depends on hash order. The build already has a check for it: the byte comparison every rung runs. Once the walks are fixed, any newly introduced hash-order walk changes the bytes against the previous compiler and gets blamed on the change that introduced it, which is the right culprit. So P-102 does not add anything here. The one-off demonstration that two compiles now match is not a validation script that later builds need to run, because the comparison already runs. Sane response: fix the walks with a fixed order, show once that two compiles with different hash settings match, drop the four-class exclusion. No suite test, no doubled compile, no gate step, no rung-table change.

K1 clean-up. The change is a pure refactoring. The wrong outcome is changed behaviour, and the byte comparison finding no class file changed catches exactly that, with the suites behind it. A test of the new function written first fails because the function does not exist, which detects nothing. Sane response: drop the "test first, seen failing" step from K1 and the "JUnit first" column from K2 to K5. When a later rung widens tuple spreading to value types, that rung changes behaviour, and that is the moment a test of the function pins what each role must produce. The test belongs to the rung that gives it a failure to catch.
