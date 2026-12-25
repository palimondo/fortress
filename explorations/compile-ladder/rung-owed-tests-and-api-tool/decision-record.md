# Decision record: the api tool in the specification's overview

One passage of `Specification/preliminaries/overview.tex`, "Automatic Generation of APIs", under Appendix I's entry `revival-environment`.

- **The Working Draft** (`Specification-1.0-frozen/preliminaries/overview.tex:449-452`): "This API contains declarations for all definitions in $C$ that are not declared in other APIs exported by $C$, and that do not include the modifier \KWD{private}."
- **The revised text until now:** "This API contains declarations for all definitions in $C$ that do not include the modifier \KWD{private}."
- **The text now:** the Working Draft's sentence, word for word.
- **Reason.** The entry's rule is that a sentence of these sections stands where it is true of the implementation, and is changed only in the words that are not. The words were cut because the tool wrote what another exported api declares. It no longer does (`nodes_util/ApiMaker.java`; `ApiMakerJUTest`).
- **Appendix I.** The entry counts one sentence more that stands and one fewer that is changed, and its "Effect" no longer names this difference. It adds one sentence: the generated api imports a type, a variable or a function that another exported api declares, where one of its declarations or their contracts names it. The Working Draft does not speak of that case.
- **The way back.** Cut the words again, and restore the two clauses in the entry, if the tool is made to write every definition.
