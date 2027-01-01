# The export check that stopped asking for abstract members (row 816), 20 to 26 October 2026

**What it was about.** An api may write a member `abstract`: each object gives the body. Walk finds such a member on the object, by name. The compiled path calls it through the Java interface of the component's trait. If that trait does not declare the member, the call dies with `NoSuchMethodError`, even where every object defines it. The team's export check had refused such a component, because it counted every member of the api. Climb batch 21b took the abstract ones out of the count.

**How the change got in, without a question to the curator.**
- 20 October: an Opus worker listing ways to clear the checker's errors proposed it as way 4i, "Decision: none, since it is the text's own rule" (`explorations/reviews/array-sites-ways.md`, section 4).
- 23 October: the export probe measured it. Batch 21's planner made it fork 20, default "the team's own text". The Fable review and the coordinator passed it as not consequential. Rung E built it (`031c38bbcf`, 22:45 UTC).
- Rung E's skeptic then wrote the program that compiles and dies, and raised a question for the curator. It went onto the review list, with the change as landed for its default. The review of 21b kept that default and judged that no library call dies by it. A probe on the 24th found that 9 of the library's 12 such members would.
- 24 October, about 02:00: batch 22's record called it question 1, consequential. The coordinator launched the batch overnight at the default and did not send the question. The landing notice reported distance 0 and did not say that the zero rested on this reading (267f0358-f718); a message at 07:16 did (77d1e86e-8429).

**How it came to the curator.** They asked whether the zero could be trusted, and held batch 23 for a review first (05841e34-2cfd). That review's Fable judgement ruled that the change bends the designers' later word. The question went out at 15:10 on the 24th, with the recommendation to restore the check (b097363b-b0e9).

**The talk of 25 and 26 October.**
- 19:06: "of course, option two". The api declares it, the trait may leave it, the checker checks the final object. Then: how did we get here, "Did I make some uninformed decision that caused this?" (270e6c94-515a).
- 19:13: no, the curator had decided nothing. The answer was a list of batches and of the coordinator's own failures (56fb0d3e-53d3).
- 19:27: "not interested in the self-flagellation", and the explanation is insufficient. Who decided that dying at run time is okay, and based on what? (dc883e94-45dd).
- 19:28: an example and seven dated steps. The root cause given: a sentence that says "no body" was read as "no member" (d3a76892-a929).
- 19:35: "even more ridiculous". The curator pieced the matter together alone, and named what was missing: a logical argument of the status quo, the library's way and the current solution (e8908f4f-b422).
- 19:36: that argument, in four parts. The two paths call differently. Each of the team's two libraries followed its own path, and the compiler's prelude restates the member without a body. The revival could add 12 lines or weaken the check, and it weakened the check. The fix is to restore the count and add the 12 lines, with no body: an empty body would make the member concrete, and the checker could no longer find an object that forgets it (67ab3bbb-1171).
- 04:28 on the 26th: "Now it makes sense." The reason is the curator's: the team's later work supersedes the earlier, so 21b should have added the lines; "we must reverse this" (77222243-130e).

**What came of it.** The decision is P-158 (`edbd0d4f5b`, its reason in `5da8144e45`). The repair was first meant for batch 23 and moved to 22c (521039ec-c3be). It landed on 30 October (`cc47b637d8`): the count restored, the 12 lines added, a test that such a component is refused, and the specification's export rule revised. On the curator's worry, the other changes were swept for the same fault (a2b8baf5-442b).

**What the talk had wrong, corrected later.**
- The sentence was not misread. The specification's export rule asks a declaration only of fields and non-abstract methods (`Specification/basic/components/source-code.tex`, "Export Statements", as it then stood). The review of 21b had quoted it, and batch 22c's planner brought it out on 26 October (`0230803b6a`). So the fault was another one: a text was followed against the team's own later check and prelude, and before it was built nobody weighed the two or asked what a compiled call would do. Because P-158 asks more than the text did, the curator was asked once more on 29 October, was annoyed at the repeat, and confirmed it (c3379414-17c8, fcbe7ae9-1853).
- The count was not David Chase's of 2012. Sukyoung Ryu wrote it on 10 March 2009 (`edb516dba`). The rule's sentence is in the release of March 2008, so the check is still the later word (3d98efec-16e9).

**For whoever takes this over.** When a check by the team refuses the library, the check may be the later design. Before loosening it, read what the compiler's prelude does and run a compiled call. "The text's own rule" does not settle a fork in which the team's code says otherwise: that is a question for the curator, before the batch. And when the curator asks how something came about, they want first how the thing works, what the team did, what we changed and what follows. Who did what on which day comes after.
