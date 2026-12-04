<!-- The repoints that the judge applies for chunk "r2-whose": the giver F-379's sentence, for the applier, copied from repoint.md; the split's two repoints by hand stay in final-splits/F-375/repoint.md. -->

# Repoints of chunk "r2-whose", as applied

## Lines to change when this chunk lands

None outside the split. The chunk merges, retires and removes no entry. F-375's split moves one claim, walk's check of value types, which two lines of the review queue cite beside F-375's own claims: `review-queue.md:1446` (item 517) and `review-queue.md:979` (item 578). `final-splits/F-375/repoint.md` gives both, for the applier to edit by hand. (`repoint.md` beside this file still says that no line cites the moved claim; it was written before the fix round, and `splits/F-375/repoint.md` corrects it.)

## FACTS and POSITIONS, for the applier

- F-379 (chunk integers, landed): cut, by its words, the sentence that F-375's new line now states: "Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697)." F-375's kept line holds, word for word, "so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)", which `tests/overloading/apply.sh`, step 7, gates the cut on.
