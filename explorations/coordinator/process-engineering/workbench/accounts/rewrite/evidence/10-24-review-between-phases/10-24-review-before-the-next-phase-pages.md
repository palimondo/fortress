# The review between phase 3 and phase 4, 24 to 26 October 2026

**What brought it up.** Climb batch 22 landed on 24 October, and the compiled checker then reported no error on the twelve parts of the interpreter's library that replace the compiler's own small library (267f0358-f718). The coordinator asked for the go for batch 23, the first of phase 4, the move of the compiled path onto that library. Phase 3 would then count as done (77d1e86e-8429). The curator held the batch. They asked whether the zero was real, or whether errors had been left out or the library bent to reach it. They also feared that their own recorded decisions bent the library against its designers, which would be dearer to correct later (05841e34-2cfd).

**The first review** (proposed 331c3fac-d0d6, yes 20c5ffe3-40d4). Two Opus workers ran side by side. One measured the zero again and sorted every library change made to clear a checker error. The other laid the decisions, and the defaults landed in the curator's stead, beside the designers' texts, without a verdict. A Fable judge then ruled on both reports.

- The zero was correct for what it counted, and nothing had been filtered out (6c1ac77a-e4a7). But it was not yet the zero that phase 4 needs:
  - It held only with `Any` as the bound of a type parameter written without one. `fortress compile` still set `Object`, and that gave 685 errors.
  - The export check, which compares an api with its component, skipped top-level operators. Nine differed, among them `#` and `:`, which build every range loop.
  - Two components that `List` imports were never checked.
- One default did bend the designers' way: the export check had been weakened for `abstract` members (gap ledger row 816, told in its own episode). The curator reversed it (270e6c94-515a, 77222243-130e). Of their own decisions the judge advised withdrawing one, P-75. Several others were right, but for a wrong or stale reason (b097363b-b0e9).

**How it widened.** On 26 October the coordinator recommended calling phase 3 done and carrying the gaps into phase 4 (73971fda-20e3). The curator wanted the goal agreed first: the switch-over exists so that the interpreter's library need not be ported into the compiler's (6311a6f2-dd6e). The coordinator answered with a false date and from notes read in part, and the curator refused to go on until they had been read whole (f9f91870-0462, 28a26b81-1159, 6e95d6f8-46db). Then they doubted the premise itself. They named the bound as a possible linchpin, and asked to keep apart what the language says, how the team built it on the JVM, and how it meets Java (0fd57af9-3350).

**The second review** (plan 044baf26-82ba, yes 155d9da4-58eb) took nine founding decisions, the two riskiest first. A Sonnet scout traced the history of the bound, and an Opus probe compiled and ran programs under both bounds. An Opus worker then sorted the grounds of all nine by those three layers. A fourth piece came from the curator's question whether good designs of the compiler's library had been passed over (f50d27bb-a4b7). The first audit had left that library out on purpose (521039ec-c3be), so an Opus worker swept all changes against it. A Fable judge ruled on everything.

- All nine decisions hold (b8c67073-fdae). The layers were mixed in the written reasons, not in the decisions.
- The bound is no linchpin. Steele's `Object` of 2012 put a sentence of the draft into code on one path. Under `Any`, tuples and functions ran as type arguments (0e65d1b8-6a00, 223004e4-37c0).
- A design of the compiler's library counts for the one library if the team's later word on the language backs it, or if their checker enforced it where the text is unclear. A stub does not count. By this rule only row 816 had gone wrong.
- No part of the interpreter's library had yet been run compiled, so that premise stayed unmeasured.

**What was done with it.**

- The curator had said that, if the judgement held, phase 3 would close with one more batch or as many as needed (f50d27bb-a4b7). The coordinator still put it as an open question all day, until the curator asked whether they had not answered it already (9143ad20-909b, 5336a9b7-ff27, 6807324b-0b52).
- Climb batch 22c carried four repairs: the `abstract` members, the operators, `List`'s two imports, and `Any` for `fortress compile`. It landed on 30 October with zero errors over fourteen components, under the compile command's own setting. Batch 23 landed after it (08ca6575-0395).
- The defects went into the ledger and FACTS at once. The corrections of the decisions' reasons went wrong first (the other episode) and landed on 29 October (6f1853fb-7c1a). Smaller advice waited long: P-75 was withdrawn only on 20 December (3ef7bb34-fe98).

**What the judgements had wrong.** Both wrote "thirteen" components for fourteen (9143ad20-909b). The second called the specification unclear on `abstract` members. Batch 22c's planner found it clear, and against the decision, which now rests on the team's later work alone (6807324b-0b52). The first dated the team's export check to Chase in 2012. It is Sukyoung Ryu's, and the record dates it to 10 March 2009 only since a second correction on 28 October (commit 27d56aee5c).

**For the next such review.** A zero needs its scope, its setting and its skipped checks named beside it. The first review tested the count and the decisions but took the premises as given. Each widening came from a question of the curator's, while the coordinator twice recommended moving on.
