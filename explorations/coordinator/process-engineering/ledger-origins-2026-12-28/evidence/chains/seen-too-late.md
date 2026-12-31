<!-- Why so many bugs of ours were seen only after they had landed, traced for the new form of the ledger study's report, 30 December 2026, one question at a time over the eleven rungs that wrote 52 of the 102 judged ones (climb batches 13, 17, 29, 29b, 32, 33b, 39b). Found: nobody was asked where a rule has to hold. A rung is cut by its known cases (ledger rows, a probe's programs); its tests are these cases, and the code then lists their forms. For the numerals the list of places stood in our own specification text and in F-87, and no planner, worker or skeptic of the rungs opened it. The gate was built to keep what is proven, so its share says nothing about it. Five of the 52 were not unseen: their compiled half had been put off on purpose. -->

# Why were so many of our bugs seen too late?

**The trigger.** The report says: some 200 bugs of ours landed unseen; the judges, the merge, its review and the gate stopped 18 of 218; 82 open rows are "forms that nobody had tried".

**In short.** The trigger holds for the bugs, and not for the gate. The cause is one step before the tests. When a rung is planned, nobody asks in which places of the language its rule has to hold. The rung gets the cases that are known. They become its tests, and the code becomes a list of their forms. The next form is then a new bug.

The ground: the eleven rungs that the study names, with 52 of the 102 judged bugs since climb batch 11 that were seen late (`../view.md`, section 3). They are 13/N, 17/A, 17/L, 29/N, 29/C, 29/F, 29b/A, 32/N, 33b/G, 39b/N, 39b/W. I read their prompts by script, the sections and reports in part, and the skeptics' own programs. No row was judged anew.

## 1. Who decided which programs were tried?

**All three did, and hardly any of them had a list.** Only 39b/N and 39b/W had one, the audit's table of the numerals' places (section 7). The eleven rungs landed 161 new or renamed test programs. The prompt names 50 of them. The worker or the skeptic added the others.

- **The planner** names the programs of the ledger rows, of the probe or the prototype. Rung 29/C: "`LiteralDefaultCompiled.fss` with its `.test`, from the prototype", then twelve cases one by one.
- **The worker** gets no word on which forms to try. The skill's `tests-writing.md` of 9 October, 9 and 18 November and 9 December says how a test is written, and not which cases a rule needs.
- **The skeptic** gets one sentence: "For every construct the rung touches, programs the worker did not write, run under walk and on the compiled path". Which constructs, it had to think of. For the same fault elsewhere it was sent to "the files it edits, ... the sibling types and widths, and ... the other path". Places in the language are not among them.

The skeptics used that freedom well: 29/C's table of programs has 14 lines. It found two missing places, which it mended, and a third, a `typecase`'s selector, which became a row (R-963). So the planner's list had not bound them.

Limits: a program counts as named if its file name stands in the prompt. The sections of 13/N and 33b/G describe their tests without names, so the 50 is too low.

Sources: `CLIMB-BATCH-29.md`, section 4, C; `climb-batch-workflow.js` at `2f4b3d7d01`, lines 1124 and 1132, and the same at `c3c842fac7` and `7e6b5c1ac5`; `compile-ladder/rung-numeral-checker/SKEPTIC.md`, sections 5 and 6.

**Why the next question:** if good people tried and still missed, it matters what the missed forms have in common.

## 2. What do the missed forms have in common?

**The code lists forms, and the list is that of the tests.** The judges' evidence says it for one rung after the other:

- The checker's rule for a numeral knows `if`, `case`, `try`, a block, `do`, `atomic`, and "pass[es] over Typecase and Label" (R-1324).
- The choice among functions asks for "an argument that is a numeral", not for one whose result is one (R-1843), or looks "at top-level arguments alone" (R-1840).
- The call with any number of arguments uses "only the counts that declarations have" (R-1726).

The audit of 8 December saw how it came about: "The list grew one commit at a time. In each, the forms that its tests named were added." And: "Each construct that neither list names is a new gap."

Sources: `judged/`, under each row; `reviews/numeral-places-audit-2026-12-08.md`, "Why the departures exist".

**Why the next question:** a worker builds what the design says. So was there a design, and did it say where the rule holds?

## 3. Was the design settled before the rung?

**Yes, for what the rule does. No, for where it holds.** Each of the eleven came after a review, a probe, a prototype or an audit. The numerals had a review, a prototype and a judgement by Fable within one day. P-205, a complex rung is briefed from a concrete design, dates from 20 December, but these rungs would have met it.

- The judge asked the right question, 'Undefined: what "fixes a type"', and answered it by types: "the eight number types; a program's type". Nobody asked at which places of a program that happens.
- The prototype even said "Joins (`if`, `case`) are not built". The planner added `if` and `case`, since the judge had named a join, and stopped there (fork C1).

Sources: `reviews/literal-design-judgement-2026-11-08.md`, section 1; `compile-ladder/plan-29/probes/literal-default.md`, step 2; `CLIMB-BATCH-29.md`, fork 21 (C1).

**Why the next question:** perhaps nobody could know the places at that time.

## 4. Did the specification or the record name the missing places then?

**For the numerals, yes, and nobody on the way opened it.**

- `Specification/basic/inference.tex`, "The expected type", listed the places on 8 November: a declaration, an assignment, a declared return type, the last expression of a block "whether or not local declarations precede it", the branches of `if` and `typecase`, a `label` with its `exit`s, an argument. That is our own text, of 29 September and 8 October. F-87 holds the same list.
- Three of the bugs seen late stand in it outright: the block after a local declaration (R-1060), `typecase` and `label` (R-1324), the declared return type, of a function expression (R-1384). It has no tuple, no array literal and no call with any number of arguments.
- The team's own list is in `conversions-coercions.tex`. It ends with "expressions whose enclosing expressions constrain the types of their subexpressions", which is the general rule.
- By their transcripts, the prototype's maker, the planner, the plan's Fable reviewer, the workers N, C and F and their skeptics opened neither list. The Fable judge and rung N's judge saw the team's. Only rung T, which wrote the specification, and the gather saw ours.
- C's briefing pointed into the same file, at another section, "A Numeral Whose Conversions Tie". The list stands under calls, and the planner looked for numerals. The record of climb batch 29 doesn't name F-87.

**For the `where` clauses, the form was known and put off.** The record of climb batch 13 says that the compiled half "waits for the switch-over", with an expected failure in the suite. That of 17 puts it under R-701. Five of the 52 are that half: R-1430, R-1689, R-1743, R-1851, R-1852 (my reading of the sections). They came up when a later change let the code generator take such programs. In the new report's words they were set aside, and not unseen.

**For the calls with any number of arguments, the rule was there and could not be run.** 33b/G's briefing had the specification's general rule. But on 18 November no program ran compiled against the one library (R-1062, closed on 21 November). Its skeptic says so: "the compiled answer is read from the bytecode". Its run test landed as an expected failure "until the one library compiles whole". Nobody was given the job to look again once it ran.

**Why the next question:** the gate comes after all of them and runs everything.

## 5. What is the gate for?

**It was built to keep what is proven, and to see what the merged changes do to each other.** The curator's words of 17 September:

- "a one-off proof that does not leave a permanent check in the gate is not an acceptable process" (`850e7deb-f2d7`);
- "we are delaying the interaction between this change and the rest of the suite library compiler, like the whole thing, to the gate run after everything" (`afb9cb68-abdc`);
- 19 September: "are we growing the safety net as we progress" (`90f0ae33-0454`).

So the gate can only find what somebody has written down. Bugs in a form that nobody thought of are not its job. **This part of the trigger doesn't hold.** The gate alone stopped 4 of the 18, the merge 5 and its review 7. That measures the wrong thing.

**Why the next question:** somebody did find them in the end, so what did they do otherwise?

## 6. How did they come to light?

**By other work that ran into them, and by two tables.** 90 of the 102 were filed in December, when programs ran compiled against the one library. By the study's count, workers and skeptics of other rungs found 83 of the 132 late ones, by the way. Two tables that cross a rule with the places of the language are the named finders of 29 ledger rows: the audit of the numerals' places (16) and the design for dispatch (13). Both were made once, for one subject, after the landings.

Some had been seen before and were passed on in a sentence. 29/N's skeptic ran a numeral through an `if` at a parameter and left "a note for rung C, whose join rule may differ". 32/N's saw that a numeral in a tuple isn't converted, and put it down to two open rows.

Sources: `../rows.tsv`, dates; `../view.md`, sections 2 and 5, C; `rung-numeral-types/SKEPTIC.md`; `rung-numeral-most-specific/SKEPTIC.md`.

**Why the next question:** since 8 December the cause stood in writing. Was it mended?

## 7. When the cause was known, did the next rung remove it?

**In part, and it stopped for the same reason.** 39b/N was planned to replace the list of forms by one rule, "in place of" seven functions (fork N1). It built the common rule and kept five of the functions, because removing them is "a larger change than the rows need (fork X3)". Seven bugs of 39b/N and 39b/W still came up later, in forms that the audit's table had not crossed.

Sources: `CLIMB-BATCH-39.md`, forks N1 and W1; `compile-ladder/rung-checker-numeral-places/REPORT.md`, decision 3.

## Where the chain ends

**The cause that can be changed: a rung is cut, tested and judged by its known cases.** Its section asks "Which programs are wrong today?", and never "Where in the language does this rule have to hold, and which text says so?". Everything after it follows from that: the tests are the known cases, the code lists their forms, the skeptic has to guess the others, and a repair stops where the rows stop.

Two things around it can be changed too:
- A list that the record already has isn't found, because the briefing is put together by the rung's subject and the list stands under another one.
- What could not be run at the landing has no moment at which somebody runs it.

**Where the sources are silent:** I found no text that says why a section has no such question. The form goes from record to record (`../prompts-over-time.md`). No word of the curator's asks for it before 25 December, when the skeptic's role got "one program for each kind of caller", with four kinds.

**How far this carries:** sections 3 and 4 rest on the numerals, the `where` clauses and the calls with any number of arguments. These are the eleven rungs, and half of the judged bugs seen late. For the other half, written by 27 more rungs and others, I read only the study's own classes.
