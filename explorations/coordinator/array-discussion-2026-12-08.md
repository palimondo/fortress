<!-- The state of the array discussion with the curator on 2026-12-08, written at 18:1x UTC for the session after a clear: his questions, the answers given with their evidence, the probe's result, his direction toward a canonical Fortress form of microGPT, and what is open. Read it before the next reply on arrays, C5 or climb batch 39. -->

# The array discussion, 2026-12-08

He wants to finish the array planning before climb batch 39's planner runs. He will say when to launch the planner. Do not ask it.

## What he asked, and the answers given

1. **Why the tuple's numerals do not reach the array types.** C4 binds `(nEmbd, blockSize, nHead, headDim, vocabSize, bosId) = (16, 16, 4, 4, 27, 26)`.
   - A size in a type is a static expression: a numeral, a `nat` parameter, or arithmetic on those (`Specification/basic/expressions/constant.tex`, "Static Expressions").
   - A variable is not a static expression, even when a numeral is bound to it. The checker reads the variable's type, `ZZ32`, which does not carry 16.
   - C4 makes its arrays with `array[\E\](n)`. The factory turns the value into a size at run time by `reflect` (`Library/FortressLibrary.fss:2499-2503`). That is R-1173 on the compiled path.
2. **The class loader.** It computes a size when it makes an instantiation's class, at first use, after the checker. It reads only static arguments, and the sizes that `reflect` makes. So speed is the same either way. Static sizes buy the checker's proof of shapes.
3. **The routes to sizes in the types.**
   - A language change: a static binding at the top level, in made-up syntax `nat (nEmbd, blockSize, nHead, headDim, vocabSize) = (16, 16, 4, 4, 27)`, as Rust's `const` and C++'s `constexpr`. No team text found for it; only the specification was searched.
   - No language change: the hyperparameters as `nat` parameters of a generic object, `gpt = Gpt[\16, 16, 4, 4, 27\]()`. Probed (below).
   - The numeral keeps its type `NaturalNumeral[\2, 10, 16\]`. P-173 and P-174 close this route.
4. **The views.** All 4,192 weights live in one flat array `p`. `view(p, i)` picks a shape by the index `i`: an enum read by three switches, `matShape`, `matName` and `matOffset`. The store is not the problem. Named views at static shapes over the one store work. `matShape`'s `if` chain is a leftover of R-142, which is fixed.
5. **The corpus.** Its row count is the number of documents in its file. It stays a value in every route. R-1173 is needed for it.

## The probe (`compile-ladder/plan-39/probes/static-hyperparameters/REPORT.md`; F-450, F-451)

- Walk: C4's step and Adam, every array sized from `Gpt`'s parameters, give C4's values exactly (17 of 17 checks).
- The compiled checker: 0 error sites, against C4's 42 (F-58).
- The compiled path: sized vectors, a size-generic loader and the nine views run. The program stops at R-1172 (the loaders), R-1173 (the corpus), R-1054 (the first matrix).
- His views idea: nine named views, each at its own shape, over the one flat array, with Adam on the flat array. The checker finds no error. Walk matches C4 element by element.
- The cost in the model's text: the tuple line becomes the object's header; each view writes its shape twice (walk takes no size from the declared type); helper calls gain sizes, as `rows(rmsn[\nEmbd\], x)`.
- Open: the form of the weights; a static batch size; size relations (`nEmbd = nHead headDim`) checked at run time, or a solver (R-767).
- New rows: R-1335 to R-1338.

## His direction: C5

- His words (15:55 UTC): "I am willing to touch the C4s. Source now to more canonical Fortress now that we learned a lot more about Fortress, and we will keep the APL shapes target the current C4 like that makes sense for the DSL APL. But we can try to derive a better canonical form for Fortress here. I don't know whether we would call it C5 or what."
- His criterion: a canonical form is short. It shows spatial economy. A transliteration imports foreign concepts and grows longer.
- It is a direction, not a decision or a go. P-9 makes C4 the APL program's target, with the polishing in the vocabulary. C5 changes that frame. That is his decision.
- C4's genesis (`reviews/c4-genesis-2026-12-08.md`): Run C's brief fixed Hsu's layout as constraints; nobody chose it for Fortress. The one vector serves Adam's three whole-vector lines.

## Related state

- Item 634 (when the unboxed array store comes) is closed for now. It returns before phase 5. The coordinator's inference: the store must keep a matrix as one flat primitive array, with views as an offset and strides, or the GEMM kernel is redone.
- Climb batch 39's target, proposed at 13:10 UTC: rank 1, R-1169, R-643, R-1170; ranks 2 and 3, R-1054, R-1234, R-1171; R-1173. His point at 13:05 UTC: go through the ranks in increasing complexity, sizes on the small case first. The two generic `^T` are no defect, so they left the target.

## Next (first written)

With fresh context: take up C5's shape with him. Weigh the routes against his criterion of shortness: named sized views, static parameters against a size alias, the batch size. Say how each choice bears on climb batch 39's target.

## Added at 18:3x UTC

- He looked at the probe's code: the model grew from 5.6K to 8.0K characters (+41%), the vocabulary by 10%. The growth sits in the object header, the step's signature, the nine views and the parameter vector's type. The model's arithmetic lines changed little.
- The probe's views write each shape twice, `wte: Matrix[\RR64,vocabSize,nEmbd\] = viewS[\vocabSize,nEmbd,0\](p)`. The doubling is not forced. The static arguments on the right fix the view's return type, and the binding takes its type from it. Walk needs them on the right; the checker also accepts them on the left alone, except an offset that the result type does not hold. Checked by reading only.
- His word: "everything else is like type inference. Why would we have to declare it's a matrix? You would see it from the signature of the view return type if you care." So in C5 a binding takes its type from the call, as `wte = view[\vocabSize, nEmbd\](p, 0)`.

## The goal, in his words (18:4x UTC)

- His design: "the method signatures contain those types, but only calls supply the static parameters, and like those static parameter flow through method calls, we like that would be the native fortress." And: "conciseness is a virtue. It improves readability if you don't repeat the same stuff over and over and over again."
- His goal: "we are now hunting for whatever gap there is that would prevent us from writing the most concise canonical fortress."
- A fresh Opus worker drafts C5 at his ask ("Can you try it?"), in `explorations/run-c5/src/`. It writes the shortest form first. Where a path refuses it, it keeps the short form's text, notes the refusal, and writes the longer form that runs. Its report lists the gaps, sorted by the text they cost, each with its ledger row. It also checks C5 against C4 under walk and counts the checker's errors.

## Next

- When the C5 worker ends: save its report as `explorations/run-c5/REPORT.md`. Give him C5's model text and the gaps, sorted by cost.
- Then weigh each gap with him: a walk gap, a checker gap, a library gap or a language gap. Each one blocks a shorter canonical form.

## His questions at 19:02 UTC, and the coordinator's answer

- His words: "what do you think the static parameters in types are good for here? Can we expect anything will simplify thanks to them? Or is that fool's errand? What if we abandoned the single parameter array? What if we had split the weights into their own separate variables? Would that simplify the structure?"
- The coordinator's answer, not his words:
  - Sizes buy one thing: the checker proves shapes before the run (C4 42 error sites, F-58; the probe 0, F-450). They buy no speed (F-129). They shorten only what they replace: the shape table, the offsets, sizes passed as values. Arrays keep the team's sizes by his decision (P-84).
  - The one vector is Hsu's "aggregation" tactic, fixed by Run C's brief (`reviews/c4-genesis-2026-12-08.md` section 2). Its stated payoffs: Adam in three whole-vector lines, and one load of the nine weight files. Serialization is stated nowhere in the record; his words of 15:55 UTC are its only trace. The flat store does not lose the sizes; `view(p, i)`, a shape picked by an index, does.
  - Split weights: the views, offsets, shape table and gradient packing go; Adam and the loader grow (36 arrays in place of 4: nine Adam calls, or parameter objects that update themselves). Estimate: about the same length, a clearer structure. A third form: one flat store for Adam and the loader, nine named views bound once as fields.
  - The running C5 draft's short model was 4.75K characters at 19:0x UTC, against C4's 5.6K; it keeps the flat vector, each view's offset taken from the view before it; not yet known to run.
- At his ask (19:04 UTC: "can you maybe ask the worker to prepare a version without the views, but with split weights?"), the C5 worker got a second variant: nine weights as variables of their own sized types, no views, no flat vector, the gradients apart; Adam and the loader in the shortest form that it finds; in `explorations/run-c5/split/`. Its final report covers both variants, with one list of gaps marked by variant.
- At his ask (19:21 UTC: "Can it then try a hybrid form if that could find some balance resulting in a shorter canonical form?"), the C5 worker got a third variant, after the split one, in `explorations/run-c5/hybrid/`: any mix of the two that is shorter; one starting point given, the coordinator's, a flat store for Adam and the loader with nine named views bound once. If no hybrid is shorter, it says so with the numbers. Its report covers all three side by side.

## C5 ended (19:4x UTC); its rows into climb batch 39

- Report: `explorations/run-c5/REPORT.md`; branch merged at `ebf6e88ac0`; rows R-1339 to R-1343.
- His word (19:5x UTC): "I think you should message the planner to incorporate C5's findings. I saw some ledger rows. Probably some of them should go in." and "let's go through them."
- The coordinator's reading, sent to the planner, his to change: take R-1343 and R-1342 in the rung that edits `FortressLibrary.fss`; take R-837, R-1174, R-1341 and R-1339 as one small checker rung if a run has room (R-1339 read as settled by P-51's "unified across contexts"); leave out R-405 (needs a design), R-1340 (cause not found), R-1181 and R-13 (off the model's path). The element-by-element operations by rank are P-27's library work, a design of their own, not this batch.
