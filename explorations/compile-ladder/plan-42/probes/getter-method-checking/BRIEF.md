<!-- The brief of the probe into how the compiled checker resolves and checks a getter or setter apart from a dotted method, written by the coordinator at the curator's ask of 13:3x UTC on 2026-12-17, for an Opus worker launched at the weekly reset. -->

# Probe: getters, setters and dotted methods in the compiled checker

## The problem

The specification makes a field access a call of a getter, and a getter a dotted method (`Specification/basic/expressions/field-access.tex:24-27`; `Specification/basic/overloading.tex:232-234`). Yet the compiled checker types the same read two ways. For `rd[\T extends { A, B }\](x: T)`, with `getter v(): Dog` in `A` and `getter v(): Animal` in `B`, the read `x.v` takes the first getter in a list, so the order of the bounds decides its type (R-1113), while the same read written as a dotted method call is refused, 'Ambiguous call', in either order. The settled reading is in `explorations/reviews/jvm-name-collisions-2026-12-17/SETTLED.md`, the section on R-1113. The ranked list of that review, `RANKED.md` beside it, also names a getter and a method that share a name.

The curator's words: "The fact that the same thing is checked in one place and not in another, this sounds like there is something that should be unified in the checker. I don't know what it specifically is, but it sounds like getters and methods are being checked in a different way. But there should be like a phase that unifies that and does the checking once. ... It smells like a technical debt to me, and should probably result in a consolidation rung."

## The question

Does the compiled checker resolve and check getters and setters on a path of their own, apart from dotted methods, where the language makes them one thing? Find out where, why, and what one path for both would take.

The answer is for the next batch's plan. Climb batch 42's rung Q (`coordinator/CLIMB-BATCH-42.md`, section "Q.") makes the two-bound getter read a static error on the getter path as it stands. Your report decides whether Q's getter half stands, or is replaced by a consolidation rung.

## What the report holds

- Every place where the checker, or the code generator where it decides again, treats a getter or a setter apart from a dotted method: looking it up, judging what applies, choosing the most specific, refusing an ambiguity, and the overloading, Return Type, Meet, export and override checks. For each place, say what the dotted-method path does there instead, and whether the two give different results. Show each difference in results by a program run on the tree.
- Why each separate path exists, from the team's history (`fortress-repo`'s `references/records.md`, "The repository's history"). Say whether a rule of the language needs it, or whether it is a leftover.
- The ledger rows that each difference holds, or draft rows for the ones that no row holds.
- Whether one path can serve getters, setters and dotted methods, and the smallest change that makes it so. Write it as a draft rung for a batch: what it changes, which rows it closes, what it risks, how its behaviour is proved where the two paths agree today and where they differ, and the checker's time before and after (P-148).
- Whether rung Q's getter half should stand or go, and why.

Weigh the ways against P-181 (the order of declarations never decides a call), P-148 (the checker's speed), P-193 (no store or layout made observable) and P-198 (general structure, built to the team's whole design). Mark each way that a POSITIONS entry rules out. List each finding that would change a decision of the curator's apart from the rest.

## Limits

Change nothing on `main` but your report and its programs. Use a scratch worktree for any patch; the disk has about 27 GiB free, so remove it when done. Write the report with Bash, in a heredoc with a quoted delimiter, to `explorations/compile-ladder/plan-42/probes/getter-method-checking/REPORT.md`, commit it with its programs and push. Give a short version in your final message.
