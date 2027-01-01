# The days: how the export check came to let a component leave out its api's `abstract` members, 20 to 26 October 2026

*Written before the account was opened, and changed afterwards in two things only: the curator is "they" throughout, and the sentence on the reason for the decision now says that the question of 24 October had already named it. Times are UTC.*

**What brought it up.** In phase 3 the aim was to bring the checker's errors on the interpreter's library to zero. One error was the export check's. That check compares an api (`.fsi`) with its component (`.fss`), and the team's version refused a trait that has fewer members in the component than in the api. Twelve members that the api writes `abstract` are missing from the component's traits (`String`'s `split` and six more, and five others). The objects below the traits define them.

**How the check was weakened.**
- On 20 October an Opus worker listed ways to clear such errors. One was to let the check skip api members written `abstract`. Its ground was one sentence of `apis.tex`, and it wrote "Decision: none" (`reviews/array-sites-ways.md`, `de6d5e5c8`).
- Batch 21's planner took this over as fork 20, "the team's own text", under the forks that are not consequential. The Fable review and the coordinator let it pass.
- Rung E of batch 21b built it on 23 October (`031c38bbc`). The export error fell to 15 entries, and with batch 22 the distance became 0.
- Rung E's skeptic then wrote the small program that nobody had written before: api and component compile, and the client's call dies with `NoSuchMethodError`. The old check had refused that component. The skeptic named it a question for the curator, and it became row 816.
- The review of 21b kept the reading. Batch 22's record made it question 1, consequential, with the landed reading as its default. The coordinator launched batch 22 at 02:00 on 24 October without sending the question.

**How it came to the curator.** They held batch 23 and had phase 3 reviewed. The judgement said "Bends. Reverse" (`reviews/phase3-exit/judgement.md`, 3.1), and a probe had shown that 9 of the 12 members would die once programs compile against this library. The question went to them at 15:10 on 24 October with three options: leave it, return to the team's check and declare the 12 members, or have the code generator copy the members (b097363b-b0e9).

**The talk.**
- The curator answered on 25 October: "of course, option two", and asked how the project had got here and whether they had made an uninformed decision (270e6c94-515a).
- The coordinator said that the curator had decided nothing, and told who had passed what on, ending in two failures of its own (56fb0d3e-53d3).
- The curator wanted no "self-flagellation". They still did not know what had been decided, who had decided it and on what ground, and called a death at run time "a ridiculous state" (dc883e94-45dd).
- The second answer had an example and seven dated steps, with a misread sentence as the root cause (d3a76892-a929). The curator found it "even more ridiculous", pieced the matter together alone, and said what was missing: what the status quo was, what each library's way was, and what the solution is now (e8908f4f-b422).
- The third answer followed that order. Walk finds a method on the object by name; compiled code calls through the trait's interface. The compiler's prelude repeats the abstract member without a body; the interpreter's library, written for walk, sometimes leaves it out. Where the two met, one could add 12 lines or weaken the check, and 21b weakened the check (67ab3bbb-1171).
- "Now it makes sense." The curator then gave the reason, which the question of 24 October had named and none of the three answers had: the team's later work supersedes the earlier, so the compiled path's way wins, "we must reverse this" (77222243-130e).

**What came of it.** Decision P-158, recorded on 25 October and given the curator's reason on 26 October: a member that an api writes `abstract` is declared in the component, with a body or without. The repair landed on 30 October in batch 22c (`cc47b637d`): the count restored, the 12 lines written, and the specification's export rule revised.

**What was said in the talk and did not hold.**
- "A misreading" was withdrawn as the cause. Another passage, `source-code.tex`, "Export Statements", asks a matching declaration only for fields and for methods that are not abstract. So the specification did allow what 21b built (F-294; 3327497e-22f4, 28 October). The fault was that nobody weighed the team's working check, which is the later word, or asked what a compiled call would do.
- The check is not David Chase's of 2012. Sukyoung Ryu wrote it in March 2009 (`edb516dba`).
- The curator confirmed P-158 on 29 October, knowing that the text asks less.

# The account held against the days

I read the account after the page above and checked where the two differ in the talk, the briefs, the reports and git. The account is sound. Its dates, commits and worker IDs that I checked are right, and it does not repeat the mistake that its file name and the talk both carry, that a misreading was the cause.

## What it lacks or has wrong, the weightiest first

1. **The curator had been told before the change was built, in words that hid it.** The account says that the curator "learned of it as a question". But at 00:41 on 23 October, 22 hours before the landing, the coordinator reported on the probe: "8 clear by changing the check to the specification's rule for apis" (86f712e6-9a01). The curator read that message, since they quoted another line of it three minutes later (a2a66d9f-e058). That evening the coordinator wrote of batch 21b that "nothing in it needs your answer" (e7f27a6e-96a0). So the label "the specification's rule" misled the curator as it had misled the planner and the reviewer. The account follows the label through the briefs and stops short of this last reader. It matters to both readers: the curator's own question was whether they had made "some uninformed decision", and a coordinator should learn that such a line does not tell the curator that a check of the team's is being loosened.

2. **Why the first answer failed is told too mildly.** The account says that it "told which batch and which worker had failed to ask". It ended in "Two failures, both ours", and the curator began the reply with "I'm not interested in the self-flagellation", asked for the plain register ASD-STE100, and asked "who decided this and based on what". These are the words by which somebody who was there knows the scene again. The lesson is also missing from `method`: an account of one's own faults does not answer the question how a thing came about.

3. **The yes of 25 October did not yet match the option.** The curator described the rule as "If the API declares it, trait leaves it, and then the checker checks on the final object". Option 2 demands more, that the trait declares the member too. The coordinator recorded option 2 as P-158 and added "Tell me if that's not what you meant" (56fb0d3e-53d3). The two pictures met only in the third answer, and the curator confirmed on 26 October. The account says that the curator "agreed", and that holding each object to the api "seemed self-evident to them". It does not say that the two differed. My own page missed this too. For a coordinator it is a useful case: a yes whose stated reason describes something else needs one more sentence before it is recorded.

4. **The end leaves the later reader with a state that has passed.** `open` says that the weakened check was still in the tree and that the question on P-158 had not been put. Both were true on 26 October. The curator confirmed P-158 on 29 October, and the repair landed on 30 October (`cc47b637d`). If accounts are meant to stop at their last day, half a sentence with that commit would still save a reader from looking for a fault that is gone.

5. **One sentence in `open` is only half true.** "P-158 in the record still gave the old reason" leaves out that since 04:30 on 26 October the entry also gave the curator's reason, the team's later work (`5da8144e45`). The wrong sentence on the specification stood beside it.

6. **Some words are not explained for somebody who was not there.** "The next phase" and "closes the phase" never say that this is phase 3, in which the checker had to accept the interpreter's library. "The same three principles" are never listed; only the first, the team's later word, is named. "Forks" stands without a gloss.

## What it has better than my page

- It shows how the label travelled, from "Decision: none" into the probe's brief and then into the planner's record. It also shows that the planner's brief had the right rule, to raise a question where the principles split, and why that did not help: nobody saw the team's check as a later word. I had only the stations.
- It says that the message announcing the zero did not mention the open question on which the zero hung. This is true (267f0358-f718), and I had missed it.
- It tells the curator's follow-up, whether the checker had been bent elsewhere, and the sweep's answer. My page lacks both.
- `method` gives the four steps of the answer that was understood, with the reason why an empty body would be wrong. A coordinator can use this directly.
- `cause` keeps what was said in the talk apart from what was found a day later, and says who found it. The sources bear this out (F-294; `source-code.tex`, "Export Statements").

Nothing in it is foreign to these days' matter.

## The three things

**Would somebody who was there find the days again?** Yes. The course, the three answers and the turn at the third are there. They would miss their own sharpest words, and the line of 23 October.

**What would somebody with the like work do differently?** Before loosening a check of the team's, they would ask what it had prevented, set it beside the specification as a later word, and write the small client program first. They would distrust a "Decision: none" that comes from an earlier worker. Asked how something came about, they would explain how the thing works, what the team did, what was changed and what follows, without dates and without blame. The reader has to draw the first two from `course` and `cause`, since the account states only the last as a method.

**Grade: 4.** Point 1 should be mended, and points 2 to 5 cost a sentence each.

**What in its build brought the shortfalls about.** The account is told along the chain of workers and documents, so what the curator was told, and when, appears only where a question was put. That is how the line of 23 October fell out, although its message is listed under `from`. The talk itself is retold in summary with almost no quoted words, which smooths the first answer and the yes. And the account stops at its last day, so `open` describes a state that ended four days later.
