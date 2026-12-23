# Record lines of rung Q, the checker's answers asked once

## For FACTS

One new entry, in the section "The checker and the one library", beside F-235.

- **The compiled checker compares a type of a reference only with those of one outline, answers a yes-or-no judgement on two types once, and builds a type's coercion arrows once per trait table.** The outline is a number made from the names of a type's traits and its shape, with every variable read alike (`TypeSchemaAnalyzer.outline`), so a use of `=` no longer compares each two of the declarations of `=`. `TypeAnalyzer.answered(judgement, x, y)` is the memo of judgements; the ranking of candidates (`moreSpecific`), `coercesTo`, `subtypeUA`, `subtypeED`, `meetEmptyWithBounds` and the Return Type Rule go through it. It follows F-235's rule: an answer that read the kind environment stays in its analyzer and marks its reader, one that read none is shared through the trait table, and one that opened a size is not kept. Its switch is `fortress.analyzer.answers.cache`, default on. The coercion arrows, for a type without static arguments, are in `TraitTable.memoCoercionArrows`, which has no switch. With the four small integer types, the checker's work over the library fell from 602.7 to 130.4 million tree nodes walked, and the part that those types added from 219.7 to 9.9 million. Gated by `TypeSchemaAnalyzerJUTest` (2n types of n outlines take at most n comparisons) and `AnswersMemoJUTest`. Detail: `compile-ladder/rung-checker-answers-asked-once/REPORT.md` sections 1, 2 and 4; `perf-probes/checker-library-growth/REPORT.md` sections 3, 5 and 7.
  - Its limits: the node counts were taken on e95e207f4e by the probe, not on the landed tree. Two generic declarations are still compared each time, since their static parameters get fresh names, so no memo answers for them: 27 of the 130 million nodes. FortressLibrary's api and its component share no trait table, so each checks the library's overload sets again.
  - What a later worker would get wrong without it: they would give a new judgement on two types a map of its own, keyed without the context that it reads. They should call `answered`.
  - Its evidence: the count stage on a45ec22ded and on 80be5e7e54, one run each in one session at loads of 20 and 23: 449.9 s and 151.7 s, 345.3 s and 152.4 s of user time, tables and outputs equal. The unit test fails on the base with 256 comparisons for 32 types of 16 outlines, and passes at 16. The probe's audit of 6.4 million answers found no difference.
  - Its unfixed defect: NEW-Q-1.

F-240 gives the count stage's time at the last landed gate, about 180 s. This batch's gate gives a new one.

## The ledger

No row closes, and no row changes. One new row, for the section "5. Overloading on the compiled path: checker and dispatch":

| NEW-Q-1 | the compiled checker never finds two written types with a type parameter alike, the same text twice included, so `TypeSchemaAnalyzer.removeDuplicates`, which drops the duplicates from the type of a reference, keeps them | NEGATIVE-BOUNDED | implementation gap (checker) | silent | none | climb batch 43 rung Q | `syntacticEqGeneric` (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:274` at 80be5e7e54) instantiates each bound with the type's static arguments (`:301`); a bound declares no static parameter, so `staticInstantiation` answers `None` (`useful/STypesUtil.scala:752`). In a Scala program over `TypeParser.typeSchema`, `syntacticEq` of `[T]List[T]` with itself is `false`; `removeDuplicates` keeps 32 such types of 16 texts. By reading, `:278` answers a type with a lifted static parameter `false` too. No run shows a wrong result in a Fortress program. |

## The handover line

Rung Q: the checker compares a reference's types within one outline, answers a judgement on two types once, and keeps a type's coercion arrows; the count stage fell from 449.9 s to 151.7 s in one session under load, its table and output equal. The amount is held by `TypeSchemaAnalyzerJUTest` and `AnswersMemoJUTest`. Left open: the comparison of written types never finds two types with a type parameter alike (NEW-Q-1).

## Revival change

Revival change: none. The four patches change how often the checker computes an answer, not any answer, so no program is accepted, refused or run otherwise.
