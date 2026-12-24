# Decision record: one definition for the declarations of two apis

Climb batch 44, run 2, rung E; written with the batch's record. The Working Draft of February 2011 is `Specification-1.0-frozen/`.

## 1. "Export Statements"

- **Passage.** `Specification/basic/components/source-code.tex:322-328`, with its box.
- **Original.** None. The sentence stands after the paragraph "A component must provide a declaration, or a set of declarations, that satisfies every top-level declaration in any API that it exports" (`Specification-1.0-frozen/basic/components/source-code.tex:312-320`), which is unchanged.
- **New.** "One definition must not participate in satisfying declarations of two exported APIs."
- **Reason.** The team decided it: the draft note at `Specification/basic/components/intro.tex:41`, "A definition in a component must not match more than one declaration in exported APIs", came with "[spec] Added the technical decisions since F1.0beta and the issues to discuss" (Sukyoung Ryu, `93f5018fd2`, 11 November 2009). A release build hides the note. Since climb batch 44's run 2 the compiled export check refuses a function or a variable by this rule too (R-1605), so a reader of a release build has to find it.
- **Two apis, not two declarations.** The note's words taken alone would refuse a wider function of the component that satisfies two overloaded declarations of one api, which the paragraph on top-level function declarations allows (Appendix I, "revival-export-cover"). The note's title is "Declaration exported by multiple APIs", so the sentence speaks of two apis.
- **An api that comprises others** is in no text of a release build, so the sentence does not name it. Appendix I says that a declaration which two apis hold so counts as one.
- **Way back.** Strike the sentence and its box; the rule is then in the draft note alone.

## 2. Appendix I

`Specification/appendices/changes.tex`, "One definition for the declarations of two APIs" (`\seclabel{revival-export-one-definition}`), after "A method without a body that the API does not export". Its effect names two departures, R-841 and R-1227. The front matter's paragraph on the revision (`Specification/fortress/preamble.tex:60-70`) stays true.
