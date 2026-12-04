<!-- The re-sort's chunk "overloading": the judge's final-repoint.md, every line of repoint.md, applied with its groups (F-245 into F-281, F-292 into F-296, F-252's case of a generic trait's functional methods now F-26's, and the claims kept for or taken from other chunks), for the applier; the split's own repoints are in final-splits/F-281/repoint.md. -->

# Repoints for the chunk "overloading"

## Lines to change

- `explorations/coordinator/tools/orientation/regression/key.md:172`, an evidence list: "F-145, F-147, F-400, F-292; ...". Cite F-296 in place of F-292: F-296 now states why `XXXOverrideGenericReturnTypeNotSubtype` writes `T extends Object` (its `override` overrides nothing under `Any`).
- `explorations/coordinator/tools/orientation/regression/key.md:258`, the scope of a case: "... (F-81, F-245)". Cut "F-245": F-245 is merged and its breakdown cut; F-81 stays.
- `explorations/coordinator/tools/orientation/regression/key.md:264`, an evidence list: "for the scope, F-281, F-81, F-245 and R-584". Cut "F-245": F-281, which the line already cites, holds the check of every operator.
- `.claude/skills/fortress-repo/references/sources.md:711`: "a functional method of a generic trait or object compared on its instance, ...; FACTS F-26 and F-252." Cut F-252: the claim left F-252 for F-26, which the line already cites.
- `.claude/skills/fortress-repo/references/sources.md:721`: "the functional methods of a generic trait unchecked at load, F-26, F-252 and ledger R-780". Cut F-252: F-26 now holds that case with R-780.
- `.claude/skills/fortress-repo/references/sources.md:1001` cites F-281 for R-814: this is in `splits/F-281/repoint.md`, for `record.py split` (the new imports entry, NEW1).

## Lines that keep their citation

- `.claude/skills/fortress-repo/references/sources.md:856` (F-281 for `selfComprised`): F-281 keeps that sentence until the chunk comprises moves it to F-250; the applier repoints the line then.
- `.claude/skills/fortress-repo/references/sources.md:712`, `:723`, `:1651`, `:1652` (F-26 with F-253 and F-405): F-26 still holds the declared-domain choice and the generic dotted methods' rule.
- `explorations/coordinator/tools/orientation/regression/key.md:56`, `:57`, `:264` (F-26, F-27, F-252): each entry keeps the claim that the key cites; `:264`'s F-245 is cut above.
- The batch records and finished reviews that cite F-245 or F-292 (`CLIMB-BATCH-19.md`, `CLIMB-BATCH-21.md`, `climb-batch-21/RECORD.md`, `CLIMB-BATCH-22c.md`, `CLIMB-BATCH-35.md`): finished records.

## FACTS and POSITIONS, for the applier

- F-81 (chunk arrays) cites F-245 for the breakdown of the 191 errors of climb batch 21's base. The merge cuts that breakdown, so cut F-81's "F-245" rather than let `record.py merge` repoint it to F-281.
- F-276 (chunk arrays) cites F-245 for the same breakdown (its 54 known fixes). Cut its "F-245"; F-276 states its own count.
- F-278 (chunk arrays) cites F-245 twice for the same breakdown (its 124 of the index bound). Cut both; F-278 states its own count.

## In the ledger

`proposals.rewrite` cuts every number of a chunk entry from the rows that named one: R-416 (F-155; and F-91, outside the chunk, cut as every `F-N` of a rewritten row), R-539 (F-252), R-936 (F-27), R-499 (F-75) and R-572 (F-142).

## Once the givers' chunks land

- F-403 (chunk integers) keeps its claims 7 to 9 (AplCore's `≡` and `≢` in one set with the library's) until this chunk lands; they are now in the new imports entry. Any line that cites F-403 for them then cites the new entry.
- F-379 (chunk integers) keeps its claims 7 and 8 (walk's load check over the five number types as objects) until this chunk lands; they are now in F-375.
- F-416 (chunk classes) keeps its claim 7 (an undeclared operator in a chain refused at load) until this chunk lands; it is now the new entry F-?1 under "Landed semantics", not in F-419. Any line that cites F-416 for it then cites the new entry.
