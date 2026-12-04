<!-- The writer's proposals for round 2's chunk "r2-owed" of the FACTS re-sort, 2026-12-04: for seven landed entries, the few words beside a mark or a pointer that say whose a decision is, as findings.md and assessment.md ask. -->

# Proposals: chunk "r2-owed"

Base: `main`, the entries as round 1 landed them. Each entry is a **reword**: no claim moves in or out, no claim is removed except F-298's pointer to a skill, and no row is rewritten or added. So there is no `proposals.rewrite`, `proposals.add`, `splits/` or `repoint.md`. The mechanical checks print nothing: no opening changed, and no row is written.

Size: the seven entries hold 9,762 characters before and 10,341 after the fix round (10,212 at the first round). Each added sentence or clause is a mark or a pointer's few words, which the re-sort's rules ask for ("The shape of an entry": a mark says whose the choice is, and that the curator has not decided it where he has not). The decision that each changes: without it, a worker takes a default as the curator's settled rule, and builds on it or leaves it unasked.

Where each claim of `plan.md` stands: every claim of every entry stays in its entry, in the sentence where round 1 placed it. Only the sentences below changed.

## F-92

**Changed sentence:** "The bound is a worker's choice at the default of the tuple-comparisons judgement, way 1b, which the curator has not decided (`reviews/tuple-comparisons-judgement.md`; `compile-ladder/rung-tuple-orders/REPORT.md` section 1)."

- Meaning: unchanged in what the code does. The mark now says, as its sources do, that the curator has not decided the bound.
- Source: `findings.md`, F-92, word for word except "built" removed, since "a worker's choice at the default" says it. Ground read: `rung-tuple-orders/REPORT.md` section 1 ("listed for his review"); P-154 ("The tuples' own rule is not decided here"); review-queue item 213, moved to the learning file at the cleanup of 2026-11-05 with no answer.

## F-93

**Changed sentence:** "The design is a worker's choice at a default that the curator has not decided: the generator-size judgement's recommendation, its ways 1, 3 and 6, one for each of the three shapes (`reviews/generator-size-judgement.md`; the rung's report section 1)."

- Meaning: unchanged. The mark now says that the curator's answer is pending. As `assessment.md` asks, one mark covers the whole design, the two departures from the team's library included.
- Source: `findings.md`, F-93; `PLAN.md` item 45 ("built at the judgement's ways 1, 3 and 6 while his answer is pending ...; default, as built (F-93)"); review-queue item 39, open ("Default: as built"). "As the judgement recommends" became "the judgement's recommendation" to keep the sentence one statement.

## F-237

**Changed sentences:** "The specification is silent on the place of the error. The place is the coordinator's choice, at a default that the curator has not decided (`coordinator/CLIMB-BATCH-16.md`, call 4)."

- Fix round: "It is" became "The place is", and "the place" became "the place of the error", since `check.md` found that "It" could be read as the specification.

- Meaning: unchanged. The mark now says that the place is listed for the curator as a default.
- Source: `findings.md`, F-237; `PLAN.md`, "Climb batch 16, listed for his review" ("... with the coordinator's call 4; F-237). Default: as landed.").
- Wording: `findings.md` reads "the coordinator's call". I kept "choice", the word that the entry already used and that the re-sort's rules use for a mark ("the coordinator's choice (...)"). The meaning is the same. One sentence became two, so that the silence of the specification and the owner of the choice are each one statement.

## F-298

**Changed and added sentences:**

1. Added after "A string under that package that names no public static method is a static error.": "This error is given only under that package, not to every string that names no helper: a worker's reading of P-58, at a default that the curator has not decided (`compile-ladder/rung-natives-compiled/REPORT.md`, "Decisions", 3)."
2. "A declaration with a varargs parameter is refused too, and whether it should be rewritten instead is the curator's to decide (R-849)."
3. Removed: "The `fortress-repo` skill's `references/compiler.md`, "Natives", gives the messages." (plan.md claim 9).

- Meaning: unchanged for what the code does. Sentence 1 marks a choice that the entry stated as a property. Sentence 2 says whose R-849's question is, where "is open" gave only its state.
- Source of 1 (beyond `findings.md`, raised by `assessment.md`): `rung-natives-compiled/REPORT.md`, "Decisions", 1(a) and 3 ("The refusal only under the helpers' package (fork 3). Way not taken: refuse every string that names no helper"); `PLAN.md`, under "Climb batch 23, listed for his review" ("Fork 3 of climb batch 23's record, its reading of P-58's 'refuse a string that names no helper' ... Default: as landed"). The decision that it changes: without the mark, a worker could take the package-keyed refusal for P-58's settled rule, or refuse every string that names no helper. I wrote "a reading of P-58", not "fork 3's reading": "fork 3" is a handle of a batch record that no skill defines, and the report section that the pointer names holds it.
- Fix round, sentence 1 (`check.md`, F-298: fidelity and rule). The first round's "Only such a string is refused" said more than its source: the report chose only where the error 'names no static helper' is given, and the entry's next sentences name other bodies that a compile refuses. The new sentence states the choice as the source does: "**The refusal only under the helpers' package** (fork 3). Way not taken: refuse every string that names no helper" (`rung-natives-compiled/REPORT.md`, "Decisions", 3, read). It now says whose the reading is, a worker's: `CLIMB-BATCH-23.md` was "Drafted ... by an Opus planning worker", fork 3 is a default of its "Forks the batch takes", and the rung kept it (the report's line 23 and "Decisions", 3, read). The wording is `check.md`'s proposal, checked at these sources.
- Source of 2: `findings.md`, F-298; R-849's notes ("whether one is rewritten or refused is for the curator"). `findings.md` reads "is the curator's"; I wrote "is the curator's to decide", the form that F-146 and F-176 use.
- Removal of 3 (beyond `findings.md`, raised by `assessment.md`): no entry names a skill (`resort.md`, "The shape of an entry"; R07 section 6, rule 6). The decision looked for: a worker who must find a refusal's message. That worker has the skill loaded, and rows R-849, R-865, R-884 and R-882 quote the messages, so the worker finds them without the sentence. Search: `git grep -n -w F-298` finds no live file that cites F-298 for the messages; the skill's `sources.md` cites F-298 in the other direction, as a source of `compiler.md`, "Natives", and that stays true. The map's fate for claim 9 was "stays"; the rule overrides it.

## F-417

**Changed sentence:** "Where the pattern or the value is not such a tuple, the pattern's one name binds to the whole value: the rung brief's default, which the curator has not decided (`coordinator/CLIMB-BATCH-37.md`, section 3, fork W1; `rung-walk-evaluator-small-defects/REPORT.md`, "Decisions", 2)."

- Meaning: unchanged. The mark now says that it is a default that the curator has not decided.
- Source: `findings.md`, F-417; `CLIMB-BATCH-37.md`, section 3, item 9, W1 ("Default: so."). The batch ran on the curator's go for its forks as a group, which ruled on no single fork (`assessment.md`, F-417).
- "Fork W1" stays only inside the pointer, as the place in the batch record, not as a handle in the sentence. The added words say nothing on whether the form `(first, ZZ32) => first` stands, which R-1064 contests.

## F-146

**Changed pointers:** "(R-683; whether two different size parameters count as different sizes is the curator's to choose)" and "(R-767, deferred by default; a solver is the curator's to decide)".

- Meaning: unchanged. Each pointer now says whose the decision on its row is.
- Source of the R-767 words: `findings.md`, F-146, word for word; `PLAN.md`, "Climb batch 17, listed for his review", C.worker.1 ("Plan a solver of sizes, or leave the case deferred? Default: deferred").
- Source of the R-683 words (beyond `findings.md`, raised by `assessment.md`): R-683's notes ("The reading is the curator's to choose"); `PLAN.md` ("R-683 (`CONTESTED`) ... default kept, gated"). - Fix round (`check.md`, F-146: rule and wording). "contested" is cut: it is R-683's status word, which leaves the entry by `resort.md`, and the rule makes no exception for consistency with F-20, F-71, F-129, F-140 and F-382 (outside the chunk, left to a later pass). "its reading" is replaced by what is to be chosen, since the cold reader could not tell what it named. The words are R-683's own claim ("the compiled checker counts two different size parameters as different sizes") and its notes ("The reading is the curator's to choose"), read in the row.

## F-176

**Changed pointer:** "Neither path infers a size parameter written inside an operation (R-767, deferred by default; a solver is the curator's to decide)."

- Meaning: unchanged. The words are the same as in F-146, as `assessment.md` asks.
- Source: as F-146's R-767 words.

## Questions for the curator

None. Each added word restates what its source already holds.

## Not fixed in the fix round

`check.md`, "Pre-existing, outside this round", lists five points in sentences that this round does not change (F-417's "each plain name" against R-964; F-176's silence on two different size parameters; F-298's "walk's world"; F-93's "the three shapes"; F-92's R-1211). `findings.md` names none of them, and the brief says to change nothing that no finding names. They stay for the coordinator. The cold reader's other open points are in the same old sentences, or are terms, which go to `concepts.md`.
