I made two commits to the `fortress-repo` skill for climb batch 38c's landing. Both pass the lint with no hits, and neither is pushed.

**Commits**
- `f391a389c3`: the orientation update installed in `revival-changes.md`, with its provenance in `sources.md`.
- `f43e5fd012`: the area parts brought in line, with their provenance in `sources.md`.

**Sections installed from the orientation**

The judge marked all seven sections "install" and held none. Four of them change text, and the file goes from 17,620 to 17,744 characters, still over the size budget.
- **Static parameters, `where` clauses and sizes.** The text said that only the checker gives a call written as an argument its context, and told workers to write that call's static arguments (R-705). That was a workaround for a defect. It now gives the rule: a type parameter that a call does not fix takes its bound, narrowed by the call's expected type (P-48). If a call fails as written, a call written as its argument is tried again with each declaration's parameter type (P-51). The example is `takesBox64(mk())`.
- **The same section, its list of silent defects.** The dotted-call line now cites R-1313 beside R-777 (F-446).
- **Numbers.** The narrowest default now applies only "with no expected type" (P-173).
- **Dispatch and overloading.** ", which the Working Draft refuses" is cut from P-45's example, because it was history.
- **Opening.** "A line that opens 'Silent defect'" becomes "A passage marked 'Silent defect'", which "gives no error on at least one path". The old words missed the marks inside a paragraph, and missed R-918 and R-1008, where one path does give an error.

**Sentences changed in the area parts**
- **`compiler.md`, "What the compiled path cannot compile yet".** The paragraph said that a compiled `println` of a number or a boolean fails against the one library, and told workers to write none. That paragraph is cut, because such a `println` now runs. Ground: R-1098 (fixed), F-443, F-444, and `one_library_tests/OneLibraryRunHalf.test`.
- **`compiler.md`, the same section, abbreviated types.** The text said that the checker refuses an abbreviated type such as `RR64[3]` in an `extends` entry on either library, and told workers to write the type in full. It now says: "Under the compiler's prelude, which declares no array type, an abbreviated array type there crashes the checker (ledger R-1087); against the one library it compiles." Ground: F-268, R-1260 (fixed by `fb99b32ee`), and `AbbreviatedArrayExtendsOneLibrary.test`.
- **`interpreter.md`, walk's departures in "Numbers".** The text said "The rules do not say whether it is an error, so assert no value for it in a test." It now says "The rules refuse it, as at a place that fixes a type." Ground: F-342 and R-980. The list's opening sentence already makes such a test an `XXX` test.
- **`compiler.md`, "Traps of the compiled path", line 156.** This line had the same R-980 fault: "Assert no value for it in a test." It now has the same new sentence. The data names this line only in the judgement's conditions (admission item 3), not in its list of false sentences. I changed it because the same entry grounds it.
- **`compiler.md`, the speed pass, step 5.** The step now says to "give the memo a key that holds every input that the answer reads", before the audit. Ground: F-235. The sentence "A new memo of the checker follows the same rule" can now be cut from F-235.
- **`sources.md:724`.** The citation for "the unification that does not read the bound" now points to F-447 instead of F-253 (`check.md`, C4).
- **The provenance lines that cite R-1098 (`sources.md:1520`, `:1717`), R-1260 (`:1771`, `:1779`) and R-980.** These are history, so I kept them. A line in each new section of `sources.md` says that they are superseded.

**Already true, or not for me**
- **The curator's changed decisions** (P-48, P-91, P-166, P-173, P-182). The old wording of P-48, P-91, P-166 and P-182 appears nowhere in the `fortress-repo` skill. P-173's change is only an order of sentences. I changed nothing.
- **C158 (an edit refused in the same turn as a build, and a removal with a variable path).** This is about how agents work, and it is addressed to you. I made no change.

**Decisions not taken**
- **The core edit to `SKILL.md`, "The phases", step 5.** The judgement asks for a sentence that walk gains the checker's static types after the switch-over (P-12). My task's list of false sentences does not name it, so I did not add it. The alternative is to add it in P-12's own words, with no date beyond "after the switch-over".
- **The admission's items 6 to 9 (`admission.md:145-163`).** These are new material:
  - F-446, R-1313 and R-1314 in `interpreter.md`, "What walk checks";
  - F-445, F-448, F-444 and F-255 in `compiler.md`;
  - the value-object sentence in `SKILL.md`;
  - the count stage's time at `compiler.md:249`.
  
  The task allows no rule that its list does not ground, so I left them. The alternative is a separate task that places them.

**For you, the coordinator**
- **`regression/key.md` and `questions.md`** are modified in the working tree and not committed. I did not touch them. Before they are committed, case 21's **Skill** needs the two changes that the judgement lists.
- **The coordinator skill.** `SKILL.md:94` and `record.md:25` name "the team's later word (P-26)". These rest on P-26, not on P-48's old words, so the change to P-48 does not make them false. Check them if you read that change otherwise.
- **The judgement's low-cost fix.** At `revival-changes.md:62`, "If a call fails as written" could become "If the enclosing call fails as written". No reader has erred on it yet.
- **R-1008's workaround** is still in the orientation, although the rule against teaching workarounds for defects (P-180) bars it. It is for the next consolidation.
---
session 216585a3-ab4e-4292-b2d4-ced67e12729f turns 39 cache writes 70491 reads 2267647 output 14409 labels {'ephemeral_1h_input_tokens': 70433, 'ephemeral_5m_input_tokens': 0}
