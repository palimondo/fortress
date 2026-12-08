<!-- The orientation's update for climb batch 38c: what changed in `orientation.md`, and the source of each change. -->

# Sources mapping: climb batch 38c

The base is `.claude/skills/fortress-repo/references/revival-changes.md` at `65b0cace4e`. The file last changed at `c1b5926e02`. Both changes are in "Static parameters, `where` clauses and sizes".

## 1. "A type parameter that a call does not fix takes its bound": the R-705 sentences replaced by the rule

- **Removed:** "Only the checker gives a call written as an argument the enclosing call's context (P-51; `compiler.md`, "The checker's gaps", "Inference:"). So in a program for both paths, write that call's static arguments (R-705)."
- **New text:** "**A type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48).** If a call fails as written, a call written as its argument takes as its expected type each declaration's parameter type at that position (P-51). So `takesBox64(mk())` instantiates `mk[\T\](): BoxT[\T\]` at `ZZ64`. `compiler.md`, "The checker's gaps", "Inference:", gives the detail."
- **Source of the removal:** P-180, its rule that the skill drops a passage that teaches a worker to live with a defect. The passage cites P-48, which this landing changed. R-705 is open (`NEGATIVE-VERIFIED`). Its main case stops with a message. Its silent variant needs an overload at the argument's bound beside the one that the expected type picks. So it gets no silent-defect line. Walk's departure from the rule falls under the orientation's rule that a difference between the paths is a defect.
- **Source of the new text:** P-48, its narrowing by the expected type; P-51, the retry; the example, `ProjectFortress/compiler_tests/InferCallArgumentContext.fss`. The removed second sentence was the orientation's only statement of these two rules. The install's cold read of 2026-12-06 put them there (flag R3, `orientation-2026-12-06/evidence/install-cold-read.md:97`), because a walk or library worker does not load `compiler.md`. The preservation check of climb batch 38c (`preserve.md`, failure 1) and the quiz grading (`quiz-grade-1.md`, case 21) found the loss.
- **Evidence:** `admission.md`, "Passages to remove or rewrite", item 1.
- **Homes of the removed claims:** walk's lack of P-51's retry, in R-705.
- **Old provenance:** `sources.md:638` and `:1808`.

## 2. The silent defects under the three `where` forms: R-1313 added

- **New line:** "walk runs a dotted call that breaks a method's condition (R-777, R-1313)."
- **Source:** F-446, its limit R-1313 (`NEGATIVE-VERIFIED`, opened by rung E's skeptic in climb batch 38c). Walk now checks a generic function's own `where` clause at a call (R-1256 `FIXED`). A dotted call of a generic method still runs where its argument breaks the method's own clause, with no message.
- **Evidence:** `admission.md`, "Passages to remove or rewrite", item 2; the entry F-446 in `explorations/coordinator/FACTS.md`.

## 3. Fix round: three more changes

- **"Numbers", the narrowest default.** New: "A type parameter that numerals alone fix, with no expected type, takes the narrowest default that holds them all." Source: P-173, "where no other argument and no expected type fixes it". Found by `quiz-grade-1.md`, case 21.
- **"Dispatch and overloading", P-45's example.** Cut: ", which the Working Draft refuses". It is history, and the opening already ranks the papers above the Working Draft. Found by `cold-read.md`, 3.5.
- **The opening, the "Silent defect" marker.** New: "A passage marked "Silent defect" names a defect that gives no error on at least one path, and that any worker can meet." The old words, "A line that opens", missed the markers inside a paragraph. "Gives no error" missed R-918 and R-1008, where one path refuses or raises. Found by `cold-read.md`, 2.5.
