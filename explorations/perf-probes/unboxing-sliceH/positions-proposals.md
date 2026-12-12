<!-- POSITIONS sentences whose premises the unboxing probes (the store probe, slices 2, 3 and H) changed: each with its old words and the proposed new words, only the false clause changed; written by the record pass of 2026-12-12 over the probes' hand-overs, for the coordinator and the curator. Nothing here is applied: POSITIONS changes only at the curator's yes. -->

# POSITIONS: proposals after the unboxing probes

## P-84, its last sentence

The false clause: way A4 "is unmeasured". Slice 3 built it as a scratch prototype and timed it against the `double[]` store chosen in `PrimitiveArray`'s field, and slice H timed it again (F-497, which replaces F-18's sentence that the loader "does not exist and is unmeasured"). The clause before it, that the loader of the tree only renames the type parameter, stays true.

Old:

> The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), is unmeasured (F-18).

New:

> The class loader, as it makes a generic instance's class, only renames the type parameter, so it gives no instance a `double[]` field; a loader that would, way A4 of array decision A (P-85), runs as a scratch prototype and is no faster than the `double[]` store chosen in `PrimitiveArray`'s field (F-497).

## Checked, no clause false

- **P-17.** "Today the code generator boxes every number" holds of the tree; its Java models' ratios stay F-11's. The probes measured scratch patches only.
- **P-85.** Its three questions and its definitions of decisions A and B hold; the probes measured ways of A and places of B (F-497, F-500) and answer none of its questions.
- **P-162** ("a helper is one call that the JIT inlines whole"): the probes found C2 refusing the library's generic `+` and juxtaposition at `T := RR64` for their size (F-302), not a native helper; the clause holds.
- **P-169** ("`PrimImmutableRR64Array`'s two are on a compiled `double[]` class that no factory chooses until array decision A"): holds; no probe changed the tree.

## Live texts outside POSITIONS with the same false premise (not edited here)

- `explorations/coordinator/review-queue.md`, item 320: "The class loader's way is way A4 of decision A, which nobody has built or measured", and its cost line, "way A4 needs new work in the class loader and the code generator, with no measurement yet".
- `explorations/coordinator/review-queue.md`, item 37's "The other way": "A4 the loader stamps an `RR64` class, the team's `Unbox` direction"; F-502 records that `Unbox.java` says nothing of the loader or of instantiation, and that no source read states a design in which the class loader unboxes.
