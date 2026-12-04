<!-- The writer's proposals for round 2's chunk "r2-whose" of the FACTS re-sort, 2026-12-04: for each of nine entries, the clean line, the few words that say whose a decision is as restored or corrected, where each claim stands, the one split, and the questions left. -->

# Proposals for chunk "r2-whose"

Files beside this one: `proposals.apply` (eight lines for `record.py apply`), `splits/F-375/` (F-375's split, with no line in `proposals.apply`), `repoint.md`, `clean.txt` (all ten new lines) and `concepts.md`. No ledger row names an entry of this chunk in a way that changes, so there is no `proposals.rewrite` and no `proposals.add`.

Every entry here shares one fault: the few words beside a mark or a pointer that say whose a decision is. Round 1 cut them or wrote the wrong owner. Each entry starts from its round-1 text (on `main` for F-62, F-225, F-377, F-391 and F-75; in `runs/chunks/<chunk>/proposals.apply` for F-372, F-406, F-277 and F-375). Round 1's placement of each claim passed its judge and stands; this file says in full only what changed since round 1. Each change was read at its source, named below.

An entry names no review-queue item: the items go in the note line (`findings.md`, head; `judge/FJ-comprises.md`, section 1). So the judges' release wordings that name an item ("(review-queue item 559)", "(F-225; review-queue item 621)", "(review-queue item 564)") are written without it.

A fork's name alone cannot be found, so each fork mark names its plan, `coordinator/CLIMB-BATCH-N.md`, section 3 ("The forks, with their defaults"). I read each fork there.

The mechanical check of the openings prints nothing on `proposals.apply` and `splits/F-375/*.md`.

## F-62

- F-62 **The tower closure, `AnyIntegral`'s `comprises` clause, checks as written on the compiled checker, under the specification's reading of `comprises`.** The live clause lists `ZZ32`, `ZZ64`, `ZZ`, `NN32` and `NN64`. It builds P-44. The checker admits the unlisted `Integral[\I\]` by the rule for a generic subtrait of a closed trait (F-72), which the specification states (F-171); the frozen 1.0 draft refuses it. Walk does not read a `comprises` clause declared outside the main component, the library's among them (R-551). The team's spelling, `comprises Integral[\I\] where [\I\]`, stays a comment beside the live clause (P-44); to make it live would reopen P-44, so it is the curator's to decide. As written it is ill-formed, and the checker says so rightly: `where [\I\]` binds `I` without the bound that `Integral[\I extends Integral[\I\]\]` asks for, 'Ill-formed type: Integral[\I\] The static argument I does not satisfy the corresponding bound Integral[\I\]'; before that, the front end refuses such a clause on a trait that declares a coercion (R-831). With the bound written, `comprises Integral[\I\] where [\I extends Integral[\I\]\]` in place of the list, the checker finds 0 errors in every api of the one library, but the `FortressLibrary` component's overloading and export checks run out of memory at the stages' 4 GB heap, in `TypeAnalyzer.ancestors`, and finish clean at 11 GB ('#total 0', '#crash none'). A probe measured the message and the memory; no test checks either, since neither clause is live on `main`. The probe's fix past R-831's refusal, in `CoercionLifter`, and its clause are at the end of its report. Of the team's commented `comprises ... where` clauses, P-151 builds only `AnyList`'s. Detail: `compile-ladder/rung-comprises-checker/REPORT.md` section 4; for the team's spelling, `perf-probes/anyintegral-comprises-where/REPORT.md` sections 1 and 5.

Meaning: unchanged against the lines before `54fa1d2e2` (F-62 and F-121).

- Added (restored): "to make it live would reopen P-44, so it is the curator's to decide". It is F-121's claim 7, which round 1 removed at the merge. I took the assessment's wording over `findings.md`'s "its default leaving it a comment": the comment is P-44's decision, and review-queue item 284 says "Making the clause live reads P-44 anew, so it is his". Decision it changes: a worker who finds the checker now opens such variables would otherwise make the clause live as a repair. `judge/FJ-comprises.md` let the removal stand before R07's rule 5; `tests/comprises/gate.md`, gate 1, shows a new reader asking the curator the question again.
- Changed: "by F-72's rule" is now "by the rule for a generic subtrait of a closed trait (F-72)", F-72's opening in short. The pointer now says what it holds.
- Every other sentence: round 1's, as landed.

## F-225

- F-225: the line is in `proposals.apply` and `clean.txt`. It differs from `main` in two marks only, quoted below.

Meaning: unchanged against the line before `54fa1d2e2`.

- Changed, as `findings.md`: "this reading is the choice of a batch's plan" is now "this reading is a default of a batch's plan, which the curator has not decided (fork K1 of `coordinator/CLIMB-BATCH-36.md`, section 3)". Source: `CLIMB-BATCH-36.md`, section 3, fork K1, "Default: so"; review-queue item 621 holds it open at its default. F-277 cites F-225 for this default, and now finds it there.
- Changed, beyond `findings.md` (the assessment's second mark): "the coordinator's choice" for the `Containment` mixins is now "a default of the coordinator's that the curator has not decided". Source: `rung-self-type/REPORT.md` section 7, point 4, "the coordinator's default"; review-queue item 212 holds it open and consequential ("Default: widened, as built"). Decision it changes: a worker who would refuse or edit the mixins by P-146's text holds that for the curator, instead of treating it as the coordinator's to change.
- Every other sentence: round 1's, as landed.

## F-377

- F-377: the line is in `proposals.apply` and `clean.txt`. It differs from `main` in the closing marks only.

Meaning: unchanged against the line before `54fa1d2e2`.

- Changed, as `findings.md`: "the planner's choice" is now "the batch plan's default (fork K1 of `coordinator/CLIMB-BATCH-31.md`, section 3; ...point 8)", and a sentence follows the second cast: "The curator has decided neither." Source: `CLIMB-BATCH-31.md`, section 3, fork K1 ("The cast is emitted only where the value's static type is not a subtype of the declared type by the `extends` clauses ... Default: so"); `rung-self-arm-closure/REPORT.md` section 8, point 4, for the worker's cast. Review-queue items 571 and 578 left both off the lists and say that F-377 states them, so this entry is where a reader learns their standing. Decision it changes: a worker who would remove either cast as needless (the verifier needs neither) asks the curator first.
- Kept as it stands, an open question (assessment): "a trait that lists a type at a `where`-clause variable gets none, of a size or of a type (R-1173, for the size)". No row holds the type case, and no run shows whether it fails. Question 1 below.

## F-391

- F-391: the line is in `proposals.apply` and `clean.txt`.

Meaning: changed in one place, the owner of the search's staying. Round 1 called it "a worker's choice"; its own source calls it fork R1's default.

- Changed: "a worker's choice (... "Decisions" 4)" is now "the batch plan's default, which the curator has not decided (fork R1 of `coordinator/CLIMB-BATCH-33.md`, section 3; `compile-ladder/rung-api-method-index/REPORT.md`, "Decisions" 4)". Sources: the report's decision 4, "The trait table's search stays (fork R1's default)"; `CLIMB-BATCH-33.md`, section 3, fork R1, "Default: so; the worker reports whether any test still reaches it". The words "which the curator has not decided" go beyond `findings.md`: review-queue item 604 says the go took run 2's forks at the planner's defaults, and a go takes a fork at its default without deciding it (item 621's words). `judge/FJ-classes.md` ruled that no decision turns on it, since the search goes with the prelude under P-37; I keep the words because the rule asks for them where the curator has not decided, and a worker who would remove the search before the prelude goes would decide otherwise without them.

## F-372

- F-372: the line is in `proposals.apply` and `clean.txt`. It is round 1's text with two changes.

Meaning: unchanged against the line on `main`. Round 1 changed it in two places, and both are taken back.

- Changed, as `findings.md`: "Both readings ... are a worker's choice (`compile-ladder/rung-method-forwarders/REPORT.md`, "Decisions" 1 and 3)" is now "... are the batch plan's defaults, which the curator has not decided (forks M1 and M2 of `coordinator/CLIMB-BATCH-31.md`, section 3); the report's decisions 1 and 3 say how each is built (... "Decisions")". Source: `CLIMB-BATCH-31.md`, section 3, forks M1 and M2, each "Default: so"; review-queue item 559 holds the two-path case open at its default. Decision it changes: a worker who would change which declaration the class runs, or the api body's forward, asks the curator first.
- Changed, against round 1 (assessment): R-1037's scope is again "where the traits are self-typed and generic", as `main` has it. The one refused form tried is `PDiamondG`, with self-typed generic traits (`rung-method-forwarders/REPORT.md`, the programs table), and R-1037's notes give only that example. Round 1's "where the traits have static parameters" took the row's broader claim. Question 2 below is for the row.
- Kept from round 1: the closed rows' numbers cut (R-990, R-732, R-571), the two-path sentence, the one-claim opening.

## F-406

- F-406: the line is in `proposals.apply` and `clean.txt`. It is round 1's text with two changes.

Meaning: unchanged against the line on `main`.

- Changed, as `findings.md`: "the forwarder a worker's choice; the way not taken ..." is now "the forwarder a worker's choice; the curator has decided neither. The way not taken ...". Fork M2 now names its plan, `coordinator/CLIMB-BATCH-35.md`, section 3 ("M2 ... Default: so"). Source: the old line, "The curator has decided neither"; `reviews/batch-35b-review.md`, "Record defaults", which routes run 2's forks to no queue item.
- Cut, since round 1: round 1's sentence on a comprised object's functional method at a narrower return type (claim 7). Step 7 of chunk classes moved it to F-225, which states it, and F-408 holds its test and report.

## F-75

- F-75: the line is in `proposals.apply` and `clean.txt`.

Meaning: unchanged against the line before `9d1a7992c`.

- Changed, as `findings.md`: "that width is a worker's choice" is now "that width is a worker's choice, which the curator has not decided". Source: `rung-return-rule-object/REPORT.md`, "Decisions" 2 ("No decision on record covers them"); review-queue item 568 settles only the tuple half. `tests/overloading/gate.md`, gate 5, found the cut words true.
- Changed, beyond `findings.md` (the assessment's second mark): "The equal-count scope and the comparison of kinds are the rung's choices" now ends "which the curator has not decided". Review-queue item 60 holds the positional rule's scope open ("Default: as built"). P-45 has a sentence on the scope, but its history (2026-10-22 22:14Z) says a writer added it without the curator's review. Decision it changes: a worker asked to change or lift the scope would otherwise treat it as settled. Question 3 below is for P-45.

## F-277

- F-277: the line is in `proposals.apply` and `clean.txt`.

Meaning: unchanged against the line on `main`, but for the opening's shape.

- Changed, as `findings.md`: "a batch's choice at a default (F-225)" is now "a batch's choice at a default, which the curator has not decided (F-225)".
- Changed, beyond `findings.md` (the assessment): "(R-786, where which reading is right is open)" is now "(R-786, which reading is right the curator's to decide)", and "(R-713, likewise open)" is now "(R-713, likewise the curator's to decide)". Sources: review-queue item 9, on R-786, "which path moves is his"; `PLAN.md`, "Climb batch 15, listed for his review", for R-713's question. Decision it changes: a worker who would make one path move on `tint` or on R-713's pair leaves it to the curator.
- Changed, the opening (assessment, Op): it held a second claim and a limit. The opening now names what both claims read, "the self type of an F-bounded trait and the declared bounds of the static parameters", which keeps "bounds" for the search that F-50's and F-258's pointers make. The two claims and the limit ("every other rule of overloading keeps the plain signatures") are the body's first sentence.
- Kept from round 1: the cut of claim 6 (the full check's run, 191 to 183), `FunctionalMethod`'s `ast`.

## F-375 (split; see `splits/F-375/`)

- F-375, kept: the line is in `splits/F-375/kept.md` and `clean.txt`.
- New entry, from F-375: the line is in `splits/F-375/new-1.md` and `clean.txt`. Its opening: "Walk's check of value types refuses at load a trait or object that is not a value type below a value type." Fix round (`check.md`, wording): the first opening said "a declared type", which the reader read two ways, and did not say when the check runs. `enforceValueness` runs on each `FTraitOrObject`, and the test's key is `load_exception_contains`.

Meaning: unchanged against the line on `main`.

- Changed, as `findings.md`: the choices' sentence ends "; the curator has decided none of them", as the old line says. Review-queue item 564 holds the coordinator's first choice open; item 578 makes F-375 the record's statement of the others.
- Split, a departure from the map (the assessment): round 1 took walk's check of value types out of the opening, to keep one claim, and left it in the body. The map puts it under the load check's subject, but the claims file gives it its own ("walk: value types"), and no opening of FACTS leads a reader who searches for a value type to it (`facts-extract.sh 'titles:'`). By `resort.md`, "Where a claim goes", it gets a new entry. It takes:
  - the sentence on `FTraitOrObject.enforceValueness`;
  - its mark, fork V1, which round 1 listed among the planner's choices as "the check of value types". I wrote it as "the batch plan's default, which the curator has not decided (fork V1 of `coordinator/CLIMB-BATCH-31.md`, section 3)", from that fork's "Default: so";
  - its three tests, each read: `NonValueBelowValueTypeWalk.fss` asserts the refusal, 'non-value subtype of value type Stamp' (the report's "Points to report", 1); `TraitGenericMethodValueBoundWalk.fss` is R-997's home; `OverloadedGenericValueBoundWalk.fss` loads an overloaded generic bounded by a value object and runs it for an `NN32`;
  - the report's "What changed and why", item 1, and "Decisions", item 1. The report is copied to both sides.
- Added in the new entry: "so a type parameter bounded by a value object, such as `NN32`, loads". It says what the pass means for a program, from the report's item 1 and the third test. Decision it changes: a worker who writes a generic bounded by a number type under walk knows that it loads.
- Two lines cite F-375 for the moved claim, as well as for the claims that stay (fix round, `check.md`, rule): `review-queue.md:1446`, item 517 (R-997's repair is the value check's pass), and `review-queue.md:979`, item 578 ("F-372 to F-377 state what its rungs built", now also NEW1, which states fork V1). Each now means F-375 and NEW1. Neither is a lone number that `record.py split` can replace, so `splits/F-375/repoint.md` and `note.txt` tell the applier to edit each by hand. My first round said that nothing cited it, which was wrong.
- The giver F-379: the kept line holds, word for word, "so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)", which `tests/overloading/apply.sh` gates F-379's cut on. The cut is in `repoint.md`, for the applier.
- Kept from round 1: the fixed rows' numbers cut (R-998, R-1058, R-997, R-550), and claim 10 (walk's suite loaded every pair it loaded before) removed as history.

## The fix round, from `check.md` and `cold-read.md`

`check.md` passes every entry on fidelity and owes three points. All three are fixed.

1. Rule: `splits/F-375/repoint.md` now lists items 517 and 578, with the note that the applier edits each by hand (see F-375 above).
2. Wording: the new entry's opening (see F-375 above).
3. Concepts: in `concepts.md`, "value type" is corrected. My first definition, "a type that no type may extend", was the object's leaf rule, and the new entry's own test extends the value trait `Stamp`. Added: what a worker does with a default that the curator has not decided, homed in the core with `exploring.md` made to agree; the five number types as value objects; the Subtype Rule; an own generic. Dropped: the symbolic type, which `interpreter.md` already defines. Added under "For the skill writer": `SKILL.md:113` and `exploring.md`, "The choices that are yours".

The reader's other misses are on round 1's or `main`'s text, which no finding names; `check.md` lists them for a later pass and owes none of them now. They are F-377's "at the conditional's type", F-391's "the prelude's four components", F-277's "the vector pairs' shape" and F-375's "three readings".

## Decisions not taken

- F-375's split could wait. The assessment allows the coordinator to release only the restored phrase this round. Alternatives: split now (done), or keep the value-type sentence in F-375 and split in a later pass.
- F-391's "which the curator has not decided" goes beyond `findings.md` and against `judge/FJ-classes.md`'s ruling that no decision turns on it. Alternatives: keep it (done), or write only "the batch plan's default (fork R1 ...)", as `findings.md` reads.
- F-62's restored words follow the assessment ("would reopen P-44"), not `findings.md` ("its default leaving it a comment"). Alternatives: either wording; both say that the choice is the curator's.

## Questions for the curator

1. F-377: does `self`, passed at a generic object type that a trait lists at a `where`-clause type variable, fail verification for want of the cast? `TypeAnalyzer.opensSizes` excludes such a trait. One run settles it: a failure is a new row beside R-1173; a pass makes the sentence a limit. For the coordinator.
2. R-1037's claim, "refuses an object that reaches a generic trait's method along two paths", says more than its one example and the report's one tried form, both self-typed generic traits. For the ledger pass.
3. P-45's sentence on the positional rule's equal-count scope reads as the curator's word. Its history says that it is not, and review-queue item 60 holds the scope. For the coordinator.
4. For the coordinator (`check.md`): the words "which the curator has not decided" mark both defaults that are open on the curator's list and defaults that left the lists as not consequential, which `batch.md`, "The go", gives the coordinator to decide. Should the entries tell the two apart? The concept of what a worker does with such a default waits on it (`concepts.md`).
5. Carried from chunk comprises: P-44's "by them the clause is right as written" and "walk refuses the library at load with it (R-804)", R-804 fixed, disagree with F-62 and the probe. For the coordinator.
