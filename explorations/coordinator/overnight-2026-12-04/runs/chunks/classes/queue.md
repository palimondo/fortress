<!-- The re-sort's chunk "classes", night of 2026-12-04: the review-queue items that the judge files. Item 1 is the one held entry, F-23. proposals.md writes no question for the curator on an applied entry, so there is no other item. -->

# Chunk "classes": queue

1. **Does F-23 take the re-sort's rewrite?** The final text says: "The parser's `createSpan` steps back over spaces only, so a declaration that ends in `end` is unaffected". The old text joins the two halves with "and". The sources give `createSpan`'s stepping over spaces only as the cause of the comment that stays in the span, not as the cause of the exemption of a declaration that ends in `end`: "steps back over spaces only, so a comment consumed at the end of a production stays in the span; which productions consume it was not traced" (R-359). The final text's own evidence sentence says the same. So the "so" states a cause that no source gives. The rest of the final text is right: it adds the evidence and its kind from R-359 and makes the pointer to R-359 say what the row holds.
   - Entry: F-23.
   - The default that stands: F-23 as the record holds it, with "and", and without the evidence sentence.
   - The other way: the final text in this folder's `proposals.apply`. A later pass can apply it with "and" in place of "so", which settles the item without a decision of the curator.
   - Sources: R-359; `compile-ladder/rung-library-comments/REPORT.md` section 6, D1; this folder's `cold-read-2.md`, F-23, and `judgement.md`, F-23.
   - Needed by: no planned work; the next re-sort run of F-23.
