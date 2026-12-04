<!-- The report of the run plans-a of the night of 2026-12-04 on the plan of the re-sort's chunk "harness": its receivers and givers with their claims, its entries changed since the map's base, the points that the map left open for its writer, and the decisions taken. -->

# The chunk "harness": its plan

Plan: `explorations/coordinator/overnight-2026-12-04/runs/chunks/harness/plan.md`. It has a head written by hand, then the map's lines for the 29 entries in the map's order, made by `map-lines.py` as the README gives it (29 entries, 29 with a line in the map, every claims block found; 82K characters).

## Receivers: none

No entry of the chunk gives a claim outside it: `cross_chunk_parts` has no row from `harness`. The one part that leaves an entry stays inside the chunk: F-104's claim 1 goes to F-98. No entry is merged.

## Givers: the claims that come into the chunk, written by this chunk's writer

- F-9 (runtime) sends claims 6 and 7 to F-7. Claim 6: P-12 has walk run the checker after the switch-over, and walk cannot do so as it stands, since it runs with type checking and the Scala checker off and the Java checker is gone (`compiler/StaticChecker.java:228-229`). Claim 7: walk has no case for the checker's `CoercionInvocation` nodes, by reading (R-833). Nothing is copied. R-833's own claim already states claim 6, so in F-7 it can be a pointer to R-833.
- F-416 (classes) sends claims 1 and 2 to F-182, copying 9 and 10. Claim 1: the front end accepts a `dim` without its `default` clause, and `dim Length` gives no default unit. Claim 2: the compiled checker refuses any `dim` (R-26). The copies are `tests/DimWithoutDefaultWalk.fss` and `rung-front-end-build/REPORT.md`, "What changed and why, row by row". Whether a `dim` belongs with F-182's declarations is open (section 8).
- F-416 (classes) sends claim 8 to F-100, copying 9 and 10: `RatsUtil.getTempDir` deletes its `fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, leaves one. The copies are `syntax_abstractions/rats/RatsTempDirJUTest.java` and the same report.

## Changed since the map's base, `274357bd3`

I made a word diff of each line of the 29 entries and the 2 givers, reading `row N` as `R-N`.

- Changed only in their row citations: F-237, F-99, F-107, F-283, F-383, F-319, F-371 and F-182, and both givers.
- **F-239 changed more than that** (`35ab5ace9`). Claim 5 now says "R-746, walk's departure". Claim 6 was "This reading is a default, the coordinator's call at climb batch 16" and now says that the reading is the coordinator's choice at climb batch 16, after the team's tests `maybeTest` and `naturalsTest`, which write `if` on a `Maybe`. The plan tells the writer to take claims 5 and 6 from the entry, not from the claims file.
- The other 20 entries are unchanged.

## Left open by the map for the writer (section 8, remains.md, the checks of 2026-11-24)

- The whole chunk: the pilot of 2026-11-24 ran no claim that needs a build or a test. The specification entries' behavioural claims were not read against the tree (F-162, F-165, F-166, F-169, F-319, F-371).
- F-237, claim 1, is beyond its support. Whether the design is the coordinator's or a worker's is open.
- F-100: claims 1, 4 and 5 are false today. They miss `caches-one`, `cleanCache`'s restamp and `OneLibraryJUTest`. The entry also omits the deletion of the caches at the build's start. Claims 3 and 6 were not run.
- F-102, claim 2: its pointer to F-29 for `load_exception_contains` is beyond its support. F-383 holds that key.
- F-185, claim 4, cites a thing that is gone: the commented-out half is in `TestTask.java:43-44`. Claim 5's count of 121 was not taken again.
- F-165, claim 4, and F-319, claim 9 (no `.test` file beside its walk tests), are unchecked.
- F-112, claim 3: whether the rule is the curator's. This is moot if F-112 is removed.
- Defects that name no row: F-17 (1), F-98 (3), F-182 (1, 3), F-185 (4) and the incoming F-9 (6).
- F-182 names rows that no other entry names (R-18, R-121, R-122, R-120).
- F-104's part to F-98: which tests and pointers go with it was not judged.
- F-416, claims 1 and 2: whether a `dim` belongs in F-182.

## Decisions

- Entries that the map removes as not about the tree: F-112, F-162, F-166 and F-234. Three of them are cited from outside the chunk:
  - F-271 (chunk inference) cites F-166. F-271 already holds F-166's claim 6.
  - P-25 cites F-166.
  - P-150 and review-queue item 249 cite F-234.

  The plan tells the writer not to edit F-271 or POSITIONS. If it removes either entry, it lists those pointers in `proposals.md` for the applier. Because P-25 and P-150 cite the two entries as their ground, the assessor first weighs the removal against the test of 2026-12-03. A removal that would leave a decision's pointer dangling waits, and the entry stays as it is. I took this reading because it keeps the curator's decisions and stays inside tonight's scope.
- F-7 is rewritten only to take F-9's claims, although the map keeps it as it is.
- If a `dim` fits no entry of the chunk, the writer keeps claims 1 and 2 of F-416 out of F-182 and says so in `proposals.md`. F-416 keeps them in any case tonight.
- F-162 owns the subject "the specification: the generated api listings" alone. Its removal leaves the subject's rule in the skill's `references/specification.md`, as the map intends. F-166's subject keeps its other home entry, F-169.

DONE
