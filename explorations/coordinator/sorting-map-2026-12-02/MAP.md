<!-- The sorting map of FACTS of 2026-11-24, refreshed on 2026-12-02 at base 274357bd3 for the entries changed and added since, for the rules of the re-sort that the curator took on 2026-12-01 and with the experiment's characterization of entry bodies taken in: one list of subjects, the groups of overlap, each entry's disposition, the chunks for the batch mode and the pilot, the one map that a writer of the re-sort reads. Its data is in `map.json` beside it; the claims that it judged again and its scripts are in `evidence/`. -->

# The sorting map of FACTS, refreshed

FACTS is the record's file of what is established about the tree, one entry to a line under a permanent number such as F-87. Each entry was written by one task of a batch, so it holds what that task found, whatever the subject. This map is the plan of the coming re-sort of FACTS, which gives each thing one home. It was built on 2026-11-24 (`../postmortem-2026-11-24-record-regrowth/evidence/sorting-map/MAP.md`); this refresh replaces it, and a writer reads this one only. Ledger rows are cited here as `R-N`.

## Since 2026-11-24

**The base.** The refresh reads FACTS at commit `274357bd3`, `main`'s head at 00:20 UTC on 2026-12-02. There FACTS holds 348 entries. The map of 2026-11-24 read 339, at `52a959b77`.

**Why a refresh.** The map was out of date in three ways.

- The entries. Since `52a959b77`, 80 entries changed, 19 of them in their bold opening, and 9 are new: F-410, F-411, F-414 and F-416 to F-421. In 34 of the 80 the change is 30 characters or fewer: a line number, the getter `asFloat` renamed `asRR64`, a row repointed. F-175 is corrected tonight apart from this map.
- The rules. On 2026-12-01 the curator took the rules of the re-sort (`../record-consolidation-plan.md`, "Open questions for the recap", question 2). A **claim** is one thing an entry says that can be true or false on its own. Under the rules, a claim takes its own conditions, meaning, tests, evidence and report section with it when it moves. A sentence that does two jobs goes with the claim it serves. A defect's description goes to its ledger row; a bare verdict with the row's number stays, as a pointer. Only the mechanism that a worker needs stays. Nothing "goes to the report", since the report is already the entry's source: what the reader does not need is cut, and the entry's history keeps the whole earlier line. The map's dispositions came before these rules.
- The bodies. The curator asked that the refresh take in the experiment's characterization of entry bodies (question 1; `../experiment-2026-11-30-unskilled-fable/evidence/9-what-facts-entries-are-made-of.md`). The experiment gave each sentence one of six parts: claim, condition, mechanism, evidence, history or requirement. This map calls a sentence's part its **role**, since "part" is already the map's word for the claims that a split sends to another entry.

**How the map takes in the roles (a decision).** The map keeps its eight **kinds**: property, defect, history, plan, choice, detail, tests and pointer. A kind says what a claim is about. It adds the role as a second field: it says what job the sentence does for its entry. "Requirement" is read as the rules' "what it means for the work". A role other than claim names the claim it serves. The two fields answer different questions, and the rules turn on the role: they say which roles travel with a claim. So each claim now has a **fate**: it stays; it moves to another entry; it is cut; or it is gone at the base. A claim moves when its **subject**, what it is about (such as "the checker: sizes"), is another entry's: its **owner**, the entry that states the subject best, or another entry of that subject. A condition, mechanism, requirement or evidence goes where the claim it serves goes, and a test list or report pointer that serves claims on both sides is copied. A history sentence is cut. The alternatives were to replace the kinds by the roles, which loses the distinctions that the rules also need (a defect goes to a row, a worker's choice stays marked), or to map one onto the other (detail to mechanism, history to history), which the judging below found wrong for 243 of 377 such claims.

**The method.** Each step judged claims by those rules, from the claims files of 2026-11-24 (their form: `brief-claims.md` beside the old map) and FACTS at the base.

1. Step 1 read again every claim of 94 entries: the 80 changed (F-175 among them), the 9 new, and 5 of the seven entries below that did not change. It gave each claim its kind, role, subject and fate, and each entry its disposition. Its files are `evidence/claims-*.md`, in the claims files' form.
2. Step 2 judged again every claim of the kinds detail, history and plan in the other 254 entries: 275 claims, each from its sentence.
3. Step 3 judged the 49 defects, in those entries, that the map left in an entry whose home is another subject: does the verdict limit the entry's own claim, or does it move to its subject's owner?
4. Step 4 judged the 142 claims of the parts that the map split off in those entries: is each a claim of its own, or does it serve the entry's own claim? Steps 2 to 4 are in `evidence/steps2-4-judgements.md`, one table.
5. What remains is listed in `evidence/remains.md`: chiefly, in the 254 entries, the role of every property, pointer and defect claim that no step judged, whether each defect sentence is already a bare verdict, and what goes with each **part** that still moves (the claims an entry makes on another subject).

**The counts.**

- Entries refreshed: 94 in step 1 (80 changed, 9 new, 5 unchanged); 202 more had claims judged in steps 2 to 4.
- Claims judged again: 1,251 claims of 2026-11-24. By kind: property 492, detail 208, defect 181, history 140, pointer 123, tests 64, plan 29, choice 14. Step 1 judged 785 of them, step 2 275, step 3 49 and step 4 142. Step 1 also lists 89 claims new at the base, and finds 18 claims gone (16 of them defects whose rows are now fixed).
- Of the 49 defects of step 3, 43 limit their entry's own claim and stay; 6 move to their subject's owner, in F-9, F-37, F-62 and F-76.
- Of the 142 claims of step 4, 100 serve their entry's own claim and stay with it or its merge; 42 move as the map said. In step 1 the same held: of the 82 claims of the 61 old parts that it read, 41 stay, 33 move and 8 are cut or gone.
- Of the 377 claims of the kinds detail, history and plan that were judged again, all of which the map of 2026-11-24 sent "out": 243 stay, as a condition, a mechanism, evidence, a meaning or the entry's own claim; 34 go with the claim they serve to another entry; 99 are cut; 1 is gone. F-240's opening and F-53's current value, for example, were "out" as detail.
- Dispositions. A **disposition** is what the re-sort does to an entry: it stays as it is, is rewritten in place, is split, is merged into another entry, or is not about the tree. 120 of the 339 old entries changed disposition: 54 from split to rewritten, 35 from rewritten to stays, 24 from split to stays, 6 from rewritten to split, and 1 from not about the tree to stays (F-163). Of the 9 new entries, 4 stay, 3 split and 2 are rewritten.
- Totals now, over 348 entries: 85 stay, 176 are rewritten in place, 50 split, 30 merged, 7 not about the tree. On 2026-11-24, over 339: 21, 161, 119, 30, 8.

**The seven entries.** A comparison of the map with the experiment's 30 entries found seven that the map kept whole though its own claims files put their claims under different subjects. The verdicts:

- F-19 is split. The specification's rule that loops, tuples and arguments may run in parallel stays, as the owner of a new subject, "the specification: implicit parallelism". How each path forks and splits a range (claims 4 to 11, with R-982 and R-987) moves to F-350.
- F-44 is kept whole. Walk's lack of the rule (R-416) limits the claim to the compiled path, the JVM type mapping says why the rule cannot be relaxed, and the library's three changes are now half of the opening. Rewritten in place for its defect descriptions and a probe that is gone.
- F-90 is split, into four. What unites its claims is the batch that wrote them. The array and matrix declarations stay; `SUFFIX_SUM`'s loop (R-661) goes to F-133, `String`'s `left` and `right` to F-83, and `QQ`'s `ceiling` and `truncate` to F-131, each with its own test.
- F-130 is kept whole and stays. The prelude's saturating operators (R-348) and the one wrong use (R-700) limit the claim; `LinearCongruential` is one of the bodies that the claim names, with the condition under which it is right.
- F-163 is kept whole and stays. It is about the tree: its claims are properties of the tree's two copies of the specification, shown by a command. The map had called it "not about the tree".
- F-343 is kept whole and stays. The identity of string literals and their fold before the checker are one subject; `'a' || 'b'` is the fold's exception, which a worker chose to leave. A writer checks whether that is the team's design before calling it a defect.
- F-388 is kept whole and stays. The claims labelled by path are the mechanism of one design and what it means for a program, two of them bare verdicts at R-1081 and R-1082.

**Other changes.** Five subjects are new, each owned by its entry: "the specification: implicit parallelism" (F-19), "walk: spawned threads and their exceptions" (F-418), "walk: refusals at load of ill-formed declarations" (F-419), "both paths: an object expression's own members" (F-416) and "the library: boolean operators" (F-411). "The library: native bindings of strings" and "the model program: its lines on both paths" are gone: their claims serve their own entries' claims now. "Walk: two instantiations of one trait" needs no new entry, since R-416 holds it. Seven groups of overlap, sets of entries that say the same thing or overlap, are new (O96 to O102), and two old groups take new entries. Each new entry goes to its subject's **chunk**, the set of entries that one writer of the re-sort rewrites. The chunks hold 26 to 32 entries. The pilot (section 7) and what could not be settled (section 8) are refreshed.

## 1. The numbers

- Entries by shape, as the claims files give it: one subject 201; several subjects 105; mostly history or plan 19; mostly a defect 16; not about the tree 7. The **shape** says how many subjects an entry's claims speak to. A **subject** is what a claim is about, such as "the checker: sizes"; the map has 156.
- Claims by kind, at the base (2,723 claims): property 1,277; pointer 442; defect 362; tests 231; detail 212; history 137; choice 34; plan 28.
- Claims by role: 1,478 claims carry one: claim 306, condition 366, mechanism 137, requirement 129, evidence 455, history 85. They are every claim of steps 1 to 4, and every claim of the kind tests, which is evidence. The other 1,245 claims were not judged again (`evidence/remains.md`).
- Claims by fate: 2,332 stay; 273 move, to another entry or with their entry's merge; 118 are cut.
- 312 of the 348 entries take part in at least one of the 102 groups of overlap (section 4). A **group of overlap** is a set of entries that say the same thing or overlap.
- Of the 361 defect claims that stay or move, 316 name a ledger row and 45 name none. 203 entries hold at least one defect claim.
- 70 entries held a finding of the checks of 2026-11-24 (false today, beyond its support, cites a thing that is gone, a row's status disagrees, or unsettled). Step 1 found the findings of 8 of its entries settled at the base, wholly or in part, and records 6 new ones; its claims files give each.

## 2. What the sorting means for the consolidation

- 261 entries stay as one entry: 85 as they are, and 176 rewritten in place. A rewrite in place keeps one subject; it cuts what the reader does not need, sends a defect's description to its row, or corrects a claim that a check found false.
- 30 entries are merged into another entry of the same subject: each repeats it, or states one case, one exception or the history of its claim.
- 50 entries are split, into 2.2 parts on average, the part that stays included: 42 into two, 5 into three, 3 into four. A **part** of a split is the claims an entry makes on another subject, with the claims that serve them; it goes to that subject's **owner**, the entry that states the subject best, or to another entry of that subject.
- 7 entries are not about the tree. In 203 entries a defect's bare verdict stays with its row's number and its description goes to the row, or to a new row where none is named, once a writer has checked that the team did not build the behaviour on purpose.
- 2 subjects have no owner and may need a new entry: "the checker: imports" and "the library: AnyList and List". On 2026-11-24 there were 5.
- The largest subjects, by the number of entries that speak to them: "the gate: the values of the checker count and the distance" 22 (owner F-53); "walk: the load check of a generic beside a plain declaration" 12 (F-252); "the checker: the overloading rules" 11 (F-75); "the library: reductions, their identities and static arguments" 10 (F-59); "the library: native bindings of the number types" 10 (F-323); "the code generator: the classes of traits and objects" 10 (F-372); "the checker: comprises clauses and closed traits" 9 (F-72); "the compiled runtime: the one library on the compiled path" 8 (F-396); "the compiled runtime: boxing and the cost of loops" 8 (F-11); six more have 7 each. Fewer entries speak to a subject from another home than on 2026-11-24, since a sentence that serves its own entry's claim now takes that claim's subject.
- The chunks: 12 chunks of 26 to 32 entries. A **chunk** is the set of entries that one writer rewrites. No subject and no merge is cut between chunks. 28 parts (36 claims) move from one chunk to another (section 6).

## 3. The subjects

How the subjects were made, on 2026-11-24: each label of the claims files was joined to one subject of this list, by its meaning. A claim with no label takes its entry's home. The owner was chosen among the home entries: the one whose title states the subject best. "No owner entry" means that no entry has the subject as its home.

What the refresh changed: a claim judged again carries the subject that its role gives it, so a condition, mechanism, requirement or piece of evidence takes the subject of the claim it serves. Five subjects are new, each owned by the entry that holds it: "the specification: implicit parallelism" (F-19); "walk: spawned threads and their exceptions" (F-418); "walk: refusals at load of ill-formed declarations" (F-419); "both paths: an object expression's own members" (F-416); "the library: boolean operators" (F-411). Two subjects lost every claim and are gone: "the library: native bindings of strings" and "the model program: its lines on both paths", whose claims now serve their entries' own claims. "The library: order on tuples" is now "the library: order on tuples and comparison values", since it takes F-421's `CMP` and `LEXICO`. "Walk: two instantiations of one trait" needs no entry: R-416 holds walk's lack of the rule, and the entries that name it do so as a condition.

Each line gives the subject, its owner, its chunk (section 6), then its home entries, each with the numbers of its claims on the subject, and after "also" the entries that speak to it from another home.

### The checker

- **the checker: instantiation exclusion**. Owner: F-44. Chunk: comprises. F-44 (1-8), F-48 (1-6).
- **the checker: sizes**. Owner: F-67. Chunk: sizes. F-67 (1-6), F-68 (1-3), F-69 (1-5), F-140 (1-3, 5-7, 9, 12), F-146 (1-9). Also: F-50 (5), F-342 (6).
- **the checker: the overloading rules**. Owner: F-75. Chunk: overloading. F-50 (1-3), F-75 (1-7, 9), F-76 (1-4, 8, 9), F-77 (1-5), F-80 (1-7), F-245 (2, 7), F-277 (1-5, 7, 8, 10, 11), F-281 (1, 3, 11, 12). Also: F-81 (2), F-227 (5), F-223 (6, 7).
- **the checker: choice among a call's declarations**. Owner: F-408. Chunk: export. F-334 (1-5, 7, 8), F-408 (1-12). Also: F-73 (3), F-396 (14).
- **the checker: speed, memos and memory**. Owner: F-65. Chunk: export. F-43 (4-11), F-65 (1-6), F-231 (1-7), F-235 (1-7). Also: F-94 (3), F-365 (7), F-121 (5).
- **the checker: static-argument inference**. Owner: F-73. Chunk: inference. F-51 (1, 3, 4), F-55 (1-3, 5), F-73 (1, 2, 6-8), F-78 (1-7). Also: F-87 (6).
- **the checker: the expected type**. Owner: F-87. Chunk: inference. F-56 (1-3), F-87 (1, 3-5, 7), F-221 (1-7), F-364 (1-12), F-365 (1-6, 8-12). Also: F-59 (2, 3, 7).
- **the checker: numeral defaults and types**. Owner: F-342. Chunk: numerals. F-57 (1, 3, 5, 6), F-342 (1-5, 7-13), F-380 (1-9). Also: F-73 (4, 5), F-79 (4).
- **the checker: comprises clauses and closed traits**. Owner: F-72. Chunk: comprises. F-62 (1-3), F-64 (1-5), F-72 (1-6), F-94 (1, 2, 4, 5), F-227 (1-4, 6-8), F-121 (1-4, 6-8), F-270 (1-3, 5-10). Also: F-76 (7), F-281 (9).
- **the checker: where clauses and conditional extension**. Owner: F-250. Chunk: comprises. F-244 (1-8), F-250 (1-7), F-251 (1-6, 8, 9), F-255 (1-8, 10, 11), F-256 (1-8, 10, 11). Also: F-281 (8).
- **the checker: self types and intersections**. Owner: F-225. Chunk: comprises. F-225 (1-10, 14-16). Also: F-406 (7).
- **the checker: the export check and types taken from the api**. Owner: F-282. Chunk: export. F-254 (1-3, 6-8), F-266 (1-7), F-282 (1-4, 9-13), F-287 (1, 3, 5-8), F-297 (1, 3-5, 7-9), F-370 (1-10). Also: F-281 (4).
- **the checker: imports**. Owner: no owner entry. Chunk: export. No home entry. Also: F-281 (5-7).
- **the checker: the types of native helpers**. Owner: F-321. Chunk: natives. F-321 (1-4, 6-9), F-322 (1-6).
- **the checker: inheritance, override and getters**. Owner: F-88. Chunk: classes. F-88 (1-3, 5), F-226 (1-5), F-267 (1-5), F-394 (1-9). Also: F-400 (4, 6, 7).
- **the checker: the default bound Any**. Owner: F-296. Chunk: overloading. F-291 (1-10), F-265 (1-8), F-292 (2, 4-7), F-296 (1-9).
- **the checker: written static arguments against their bounds**. Owner: F-70. Chunk: comprises. F-70 (1-4).
- **the checker: well-formedness errors**. Owner: F-237. Chunk: harness. F-237 (1-5, 7-9).
- **the checker: declarations that neither path builds**. Owner: F-182. Chunk: harness. F-182 (1-5). Also: F-416 (1, 2).
- **the checker: errors outside the distance**. Owner: F-290. Chunk: export. F-290 (1-8).

### The code generator

- **the code generator: forking and the range grain**. Owner: F-350. Chunk: runtime. F-350 (1-8), F-356 (1-7). Also: F-19 (4-11).
- **the code generator: template dispatchers and generic arms**. Owner: F-136. Chunk: sizes. F-376 (1-7), F-135 (1-6), F-136 (1-10). Also: F-50 (4), F-129 (10).
- **the code generator: varargs**. Owner: F-390. Chunk: runtime. F-86 (1-5), F-390 (1-13).
- **the code generator: the classes of traits and objects**. Owner: F-372. Chunk: classes. F-338 (1-5), F-391 (1-3, 6-8), F-409 (1-8), F-372 (1-10), F-399 (1-9), F-400 (1-3, 5, 8-11), F-406 (1-6, 8, 9), F-414 (1, 2, 4, 5). Also: F-88 (4), F-352 (8).
- **the code generator: casts of self and intersection receivers**. Owner: F-377. Chunk: comprises. F-377 (1-14), F-386 (1-9). Also: F-76 (5, 6), F-225 (11, 12), F-384 (4).
- **the code generator: numeral constants**. Owner: F-340. Chunk: numerals. F-118 (1-6, 8, 9), F-304 (1, 2, 5, 6), F-340 (1-8), F-347 (1-9).
- **the code generator: label and exit**. Owner: F-373. Chunk: runtime. F-373 (1-5, 7-16).
- **the code generator: builtinPrimitive bodies and native wrappers**. Owner: F-298. Chunk: natives. F-301 (1-5, 8), F-298 (1-11), F-308 (1, 3, 4, 8-10), F-309 (1-7), F-337 (1-6), F-106 (1-6).
- **the code generator: what it refuses against the one library**. Owner: F-34. Chunk: runtime. F-34 (1, 2, 4-7), F-109 (1-5). Also: F-352 (6, 7), F-384 (6), F-181 (8).
- **the code generator: try, forbid and modifiers**. Owner: F-315. Chunk: sizes. F-315 (2-5, 7-11).
- **the code generator: closure class names**. Owner: F-389. Chunk: classes. F-389 (1-6).
- **the code generator: bytecode verification and local scope**. Owner: F-393. Chunk: classes. F-393 (1-8).
- **the code generator: generic methods on a type-variable receiver**. Owner: F-392. Chunk: classes. F-392 (1-5).
- **the code generator: local functions**. Owner: F-320. Chunk: classes. F-233 (1-4), F-320 (1-7). Also: F-181 (9).
- **the code generator: where clauses and contracts in a header**. Owner: F-181. Chunk: classes. F-181 (1-7, 10-15).

### The compiled runtime

- **the compiled runtime: boxing and the cost of loops**. Owner: F-11. Chunk: runtime. F-11 (1-6), F-12 (1-8), F-302 (1-9), F-358 (1-6). Also: F-18 (7), F-301 (6, 7), F-40 (4, 5), F-359 (5).
- **the compiled runtime: the class loader's instances**. Owner: F-18. Chunk: sizes. F-18 (1-6, 8), F-25 (1-5), F-36 (1-3), F-268 (1-6), F-384 (1-3, 5, 7-9), F-385 (1-6). Also: F-315 (1, 6).
- **the compiled runtime: sizes at run time**. Owner: F-129. Chunk: sizes. F-37 (1, 2, 4), F-38 (1-4), F-40 (1-3, 6-8), F-41 (1-6), F-129 (1-9, 11-13).
- **the compiled runtime: transactions and atomic expressions**. Owner: F-351. Chunk: runtime. F-351 (1-9), F-335 (1-7, 9), F-401 (1-9). Also: F-333 (4), F-373 (6), F-374 (7, 8).
- **the compiled runtime: the cells of mutable variables and var fields**. Owner: F-374. Chunk: runtime. F-117 (1-4), F-374 (1-6, 9-13). Also: F-414 (3).
- **the compiled runtime: component initialization and top-level variables**. Owner: F-348. Chunk: numerals. F-348 (1-9), F-120 (1-4).
- **the compiled runtime: the one library on the compiled path**. Owner: F-396. Chunk: runtime. F-9 (1-5), F-352 (1-5, 9-12), F-353 (1-6, 8-12), F-381 (1-7), F-396 (1-5, 7, 11-13, 15-18), F-410 (1-5, 7, 8). Also: F-34 (3), F-292 (1).
- **the compiled runtime: the prelude's vectors**. Owner: F-183. Chunk: natives. F-183 (1-6).

### Walk

- **walk: no static checking**. Owner: F-7. Chunk: harness. F-7 (1-5). Also: F-9 (6, 7).
- **walk: the load check of a generic beside a plain declaration**. Owner: F-252. Chunk: overloading. F-252 (1-16, 18, 19), F-257 (1-9), F-258 (1-10), F-274 (1-7), F-275 (1-8), F-318 (1-10), F-375 (1-13), F-405 (1-15), F-155 (1-6). Also: F-159 (7), F-361 (3, 4), F-379 (7, 8).
- **walk: the load check of a family's cover**. Owner: F-27. Chunk: overloading. F-27 (1-8), F-269 (1-7), F-142 (1-8), F-145 (1-10), F-147 (1-9). Also: F-245 (5, 6), F-277 (9).
- **walk: two instantiations of one trait**. Owner: no owner entry (R-416 holds walk's lack of the rule; the entries name it as a condition, and no entry is needed). Chunk: overloading. No home entry.
- **walk: refusals at load of ill-formed declarations**. Owner: F-419. Chunk: overloading. F-419 (1-5). Also: F-416 (7). New on 2026-12-02.
- **walk: dispatch on declared domains**. Owner: F-26. Chunk: overloading. F-26 (1-10), F-49 (1, 2), F-253 (1-11). Also: F-248 (3, 4), F-252 (17), F-403 (7-9).
- **walk: choice among declarations by coercion**. Owner: F-349. Chunk: numerals. F-349 (1-4, 6-8). Also: F-366 (13).
- **walk: coercion at its type checks**. Owner: F-128. Chunk: integers. F-128 (1-10).
- **walk: static-argument inference**. Owner: F-141. Chunk: inference. F-28 (1-4), F-344 (1-8), F-137 (1-9), F-141 (1-5, 8-16), F-143 (1, 4-8). Also: F-55 (4).
- **walk: reduction instantiation**. Owner: F-228. Chunk: inference. F-144 (2, 3, 5-9), F-228 (1-12). Also: F-59 (4), F-131 (9, 10), F-141 (6, 7), F-143 (2, 3).
- **walk: a generic function as a value**. Owner: F-367. Chunk: inference. F-367 (1-6, 8-12).
- **walk: where clauses and conditional extension**. Owner: F-148. Chunk: comprises. F-148 (1-4).
- **walk: a numeral's type at its place**. Owner: F-341. Chunk: numerals. F-74 (1-3, 5), F-341 (1-10). Also: F-57 (4), F-79 (5), F-304 (3).
- **walk: if conditions**. Owner: F-239. Chunk: harness. F-239 (1-8).
- **walk: comprises clauses**. Owner: F-29. Chunk: comprises. F-29 (1-8). Also: F-62 (4), F-270 (4).
- **walk: import java**. Owner: F-180. Chunk: natives. F-180 (1-5, 7-11).
- **walk: loading native helpers and its own operations**. Owner: F-299. Chunk: natives. F-395 (1-6), F-299 (1, 3-8, 11, 12), F-328 (1, 2, 5-7). Also: F-335 (8).
- **walk: spawned threads and their exceptions**. Owner: F-418. Chunk: runtime. F-418 (1-5). New on 2026-12-02.
- **walk: sizes**. Owner: F-20. Chunk: sizes. F-20 (1-7), F-222 (1-6). Also: F-74 (4), F-140 (4, 8, 11).
- **walk: array literals**. Owner: F-368. Chunk: classes. F-368 (1-11).

### Both paths

- **both paths: the fold of numerals**. Owner: F-339. Chunk: numerals. F-262 (1-9), F-339 (1-8), F-397 (1-9), F-402 (1-8).
- **both paths: a numeral at a call**. Owner: F-366. Chunk: numerals. F-366 (1-6, 8-12, 14-18). Also: F-349 (5).
- **both paths: the four numbers of a numeral coercion**. Owner: F-407. Chunk: numerals. F-407 (1-10).
- **both paths: the sum and product signs and operator headers**. Owner: F-362. Chunk: classes. F-362 (1-11).
- **both paths: math items after a primary**. Owner: F-363. Chunk: classes. F-363 (1-14), F-387 (1-5). Also: F-398 (1, 2).
- **both paths: typecase and its bound names**. Owner: F-382. Chunk: sizes. F-71 (1-5), F-134 (1-7), F-382 (1-8), F-417 (1-6). Also: F-37 (3), F-361 (5).
- **both paths: the bare Nothing**. Owner: F-21. Chunk: comprises. F-21 (1-5). Also: F-421 (4).
- **both paths: an api and a component of another name**. Owner: F-22. Chunk: classes. F-22 (1-9).
- **both paths: source spans of comments**. Owner: F-23. Chunk: classes. F-23 (1-3).
- **both paths: extends Any as Object**. Owner: F-259. Chunk: numerals. F-259 (1-3, 7-9).
- **both paths: string literals and their identity**. Owner: F-343. Chunk: numerals. F-343 (1-9).
- **both paths: character literals and Char's asExprString**. Owner: F-329. Chunk: numerals. F-329 (1-6), F-420 (1-6).
- **both paths: generic references without static arguments**. Owner: F-184. Chunk: comprises. F-184 (1-6).
- **both paths: an object expression's own members**. Owner: F-416. Chunk: classes. F-416 (3-6, 9, 10). New on 2026-12-02.
- **both paths: deterministic order**. Owner: F-232. Chunk: export. F-232 (1-8), F-108 (1-4), F-354 (1-6). Also: F-254 (4).
- **both paths: operator static parameters**. Owner: F-39. Chunk: classes. F-39 (1-4, 7-10).
- **both paths: a value's printed form and type name**. Owner: F-123. Chunk: numerals. F-123 (1-8). Also: F-328 (3, 4), F-118 (7), F-259 (4-6).
- **both paths: type assumptions**. Owner: F-325. Chunk: classes. F-325 (1-12). Also: F-391 (4, 5).
- **both paths: tuple bindings and tuple parameters**. Owner: F-369. Chunk: classes. F-369 (1-13), F-378 (1-11), F-398 (3-12).
- **both paths: exceptions that native helpers raise**. Owner: F-336. Chunk: natives. F-24 (1-6), F-336 (1-8). Also: F-353 (7), F-396 (6), F-410 (6), F-180 (6).

### The library

- **the library: the array element bound and algebra**. Owner: F-151. Chunk: arrays. F-90 (1-5, 9, 10), F-151 (1-13), F-152 (1-7). Also: F-51 (2).
- **the library: array factories and the witness typecase**. Owner: F-229. Chunk: arrays. F-159 (1-6, 8, 10, 11), F-229 (1-8, 10).
- **the library: fill and tabulate**. Owner: F-158. Chunk: arrays. F-158 (1-8). Also: F-49 (3).
- **the library: array casts**. Owner: F-264. Chunk: arrays. F-264 (1-12).
- **the library: array stores**. Owner: F-333. Chunk: natives. F-333 (1-3, 5-12). Also: F-159 (9).
- **the library: array views and slices**. Owner: F-157. Chunk: arrays. F-157 (1-6), F-279 (1-7).
- **the library: array products and shapes**. Owner: F-154. Chunk: arrays. F-154 (1-5).
- **the library: the array vocabulary**. Owner: F-156. Chunk: arrays. F-156 (1-5).
- **the library: the scalar extension**. Owner: F-119. Chunk: arrays. F-119 (1-6).
- **the library: generators and their sizes**. Owner: F-93. Chunk: arrays. F-93 (1-6), F-284 (1-6).
- **the library: reductions, their identities and static arguments**. Owner: F-59. Chunk: inference. F-59 (1, 5, 6), F-60 (1-5), F-85 (1-6), F-220 (1, 3, 4), F-242 (1-8), F-243 (2, 4, 6, 7), F-285 (1-12), F-248 (1, 2, 5, 6). Also: F-81 (7), F-144 (1, 4).
- **the library: AnyList and List**. Owner: no owner entry. Chunk: arrays. No home entry. Also: F-243 (3, 5).
- **the library: the api's members against its components**. Owner: F-286. Chunk: export. F-63 (1-8), F-286 (1-4, 6, 7). Also: F-282 (5-8), F-287 (2, 4), F-288 (4, 5), F-297 (2, 6).
- **the library: strings and their concatenation**. Owner: F-83. Chunk: arrays. F-83 (1-8), F-276 (1, 2, 4-7), F-249 (1-8). Also: F-81 (4), F-90 (7).
- **the library: declarations on the meet, and the Index bound**. Owner: F-81. Chunk: arrays. F-81 (1, 3, 5, 6, 8), F-82 (1-3), F-278 (1, 2, 4-10).
- **the library: ranges**. Owner: F-133. Chunk: arrays. F-89 (1-4), F-91 (1-5), F-133 (1-9), F-170 (1-6). Also: F-82 (4, 5), F-90 (6).
- **the library: the flat number types**. Owner: F-131. Chunk: integers. F-131 (1-8, 11, 12), F-139 (1-7), F-324 (1, 2, 6-9). Also: F-90 (8), F-359 (3).
- **the library: the number types as value objects**. Owner: F-379. Chunk: integers. F-388 (1-11), F-361 (1, 2, 6-8), F-379 (1-6, 9-12), F-359 (1, 2, 6-8).
- **the library: equality and equivalence**. Owner: F-280. Chunk: integers. F-280 (1-6), F-326 (1-9), F-403 (1-6, 10, 12, 13). Also: F-324 (4, 5), F-366 (7).
- **the library: boolean operators**. Owner: F-411. Chunk: integers. F-411 (1-8). New on 2026-12-02.
- **the library: integer shifts**. Owner: F-124. Chunk: integers. F-124 (1, 3, 7, 9), F-125 (1-7), F-126 (1-5).
- **the library: fixed-width overflow**. Owner: F-132. Chunk: integers. F-132 (1-8). Also: F-124 (4-6, 8).
- **the library: integer powers**. Owner: F-263. Chunk: integers. F-263 (1-11). Also: F-261 (2, 3), F-172 (8).
- **the library: integer conversions**. Owner: F-331. Chunk: integers. F-313 (1-8), F-261 (1, 4), F-331 (1-10). Also: F-124 (2).
- **the library: integer MIN and MAX**. Owner: F-138. Chunk: integers. F-138 (1-7).
- **the library: wrapping operators**. Owner: F-130. Chunk: integers. F-130 (1-8).
- **the library: GCD, LCM and CHOOSE**. Owner: F-316. Chunk: integers. F-305 (1-8), F-316 (1, 2, 4-9).
- **the library: integer division and division by zero**. Owner: F-312. Chunk: natives. F-312 (2, 4, 5, 7, 8), F-421 (2, 3, 5-9). Also: F-306 (3, 6), F-308 (6).
- **the library: native bindings and their counts**. Owner: F-32. Chunk: natives. F-32 (1-7). Also: F-299 (2, 9, 10).
- **the library: native bindings of the number types**. Owner: F-323. Chunk: natives. F-303 (1-8), F-306 (1, 2, 4, 5, 7-9), F-307 (1-8), F-310 (1-9), F-311 (1-7), F-314 (1-7), F-323 (1-3, 5, 6, 8-11), F-327 (1-9). Also: F-308 (2, 5, 7), F-312 (1, 3, 6).
- **the library: I/O streams**. Owner: F-332. Chunk: natives. F-330 (1-10), F-332 (1-10).
- **the library: IntMap's union**. Owner: F-230. Chunk: arrays. F-230 (1-7).
- **the library: rounding of floats**. Owner: F-122. Chunk: numerals. F-122 (1-6).
- **the library: order on tuples and comparison values**. Owner: F-92. Chunk: arrays. F-92 (1-6). Also: F-421 (1). Relabelled: was "the library: order on tuples"; takes F-421's `CMP` and `LEXICO`.
- **the library: the numeral types**. Owner: F-79. Chunk: numerals. F-79 (1-3, 6). Also: F-57 (2).
- **the library: result-only type parameters**. Owner: F-84. Chunk: arrays. F-84 (1-9).
- **the library: dead sizes in FortressLibrary's api**. Owner: F-35. Chunk: sizes. F-35 (1-6).
- **the library: comparisons at NaN**. Owner: F-319. Chunk: harness. F-319 (1-10).

### The specification

- **the specification: the generated api listings**. Owner: F-162. Chunk: harness. F-162 (1-5).
- **the specification: implicit parallelism**. Owner: F-19. Chunk: runtime. F-19 (1-3, 12, 13). New on 2026-12-02.
- **the specification: its two copies and Appendix I**. Owner: F-163. Chunk: harness. F-163 (1-9).
- **the specification: the restart's standing and what the draft left unwritten**. Owner: F-166. Chunk: harness. F-166 (1-5, 7), F-169 (1-5, 7).
- **the specification: instantiation exclusion and the examples it refuses**. Owner: F-167. Chunk: comprises. F-45 (1-6), F-46 (1-6), F-47 (1-8), F-52 (1-4), F-167 (1-10).
- **the specification: the number chapters and integer rules**. Owner: F-168. Chunk: integers. F-168 (1-9), F-172 (1-7, 9).
- **the specification: static numerals**. Owner: F-345. Chunk: numerals. F-345 (1-9). Also: F-304 (4), F-169 (6).
- **the specification: comprises clauses**. Owner: F-171. Chunk: comprises. F-171 (1-12), F-175 (1-8).
- **the specification: type inference**. Owner: F-173. Chunk: inference. F-173 (1-10), F-273 (1-9). Also: F-87 (2).
- **the specification: overloading with static parameters**. Owner: F-174. Chunk: overloading. F-174 (1-13), F-223 (1-5).
- **the specification: sizes**. Owner: F-176. Chunk: sizes. F-176 (1-10). Also: F-140 (10).
- **the specification: coercion resolution**. Owner: F-272. Chunk: numerals. F-272 (1-7).
- **the specification: omitted types**. Owner: F-371. Chunk: harness. F-371 (1-8).
- **the specification: the export rule**. Owner: F-294. Chunk: export. F-294 (1-4, 7, 8).

### The harness and the gate

- **the gate: the values of the checker count and the distance**. Owner: F-53. Chunk: export. F-53 (1-7), F-54 (1-3), F-66 (1-5). Also: F-42 (2, 3), F-61 (5), F-75 (8), F-220 (2), F-237 (6), F-243 (1), F-245 (1, 4), F-251 (7), F-254 (5), F-255 (9), F-256 (9), F-276 (3), F-277 (6), F-278 (3), F-281 (2, 10), F-288 (2), F-289 (3), F-334 (6), F-229 (9).
- **the gate: how the count and distance stages run**. Owner: F-111. Chunk: export. F-42 (1), F-240 (1-8), F-288 (1, 3, 6-8), F-289 (1, 2, 4, 5), F-111 (1-6), F-295 (1-5). Also: F-245 (3).
- **the harness: XXX tests and refusals at load**. Owner: F-102. Chunk: harness. F-102 (1-5), F-103 (1-5), F-104 (2-5), F-383 (1-7).
- **the harness: check keys**. Owner: F-98. Chunk: harness. F-98 (1-5). Also: F-104 (1).
- **the gate: threads, heaps and JVMs**. Owner: F-99. Chunk: harness. F-99 (1-4), F-107 (1-7), F-203 (1-6), F-234 (1-5).
- **the gate: step 7, the interpreter's suite compiled**. Owner: F-97. Chunk: runtime. F-97 (1-6).
- **the gate: testSystem's shards**. Owner: F-105. Chunk: harness. F-105 (1-3).
- **the harness: another build's caches**. Owner: F-113. Chunk: harness. F-113 (1-4).
- **the harness: the specification's examples**. Owner: F-114. Chunk: inference. F-114 (1-5).
- **the harness: the two test corpora**. Owner: F-185. Chunk: harness. F-112 (1-6), F-185 (1-6).
- **the gate: the method-size guard**. Owner: F-236. Chunk: export. F-236 (1-5).
- **the harness: the team's demos outside the gate**. Owner: F-283. Chunk: harness. F-283 (1-6).

### The tools

- **the tools: the build and the caches**. Owner: F-100. Chunk: harness. F-17 (1-4), F-100 (1-7), F-101 (1-3), F-404 (1-4). Also: F-416 (8).

### The repository

- **the repository: lineage and the Java 9 port**. Owner: F-165. Chunk: harness. F-165 (1-7).
- **the repository: authorship of comments**. Owner: F-317. Chunk: arrays. F-317 (1-6).
- **the repository: two runtimes**. Owner: F-179. Chunk: runtime. F-179 (1-3).
- **the repository: CompilerSystem and the compiler's prelude**. Owner: F-293. Chunk: natives. F-293 (1-5). Also: F-292 (3), F-321 (5).
- **the repository: the steps to the switch-over**. Owner: F-61. Chunk: runtime. F-61 (1-4, 6).
- **the repository: the type group's papers**. Owner: F-271. Chunk: inference. F-271 (1-6), F-300 (1-6). Also: F-166 (6), F-359 (4).

### The model program

- **the model program: under the compiled checker**. Owner: F-58. Chunk: runtime. F-58 (1-9).
- **the model program: the Java baseline and the weight reader**. Owner: F-355. Chunk: runtime. F-355 (1-9), F-357 (1-5).

## 4. The groups of overlap

Each group is given once, joined from the overlap lists at the end of the claims files of 2026-11-24. Its source names the file and the place of the item in that list: `exec.4` is the fourth item of the list in `claims-exec.md`. A group names every entry that its items name, so it is wider than the claim that its entries share. The refresh adds the new entries to two groups (O21 and O80, with F-323 to O80) and makes seven groups for the new entries' overlaps (O96 to O102). After the entries: what they share, then the chunks that hold them, with the count in each.

- O1 **Boxing and the cost of compiled loops** (exec.1): F-11, F-12, F-18, F-40, F-301, F-302, F-358, F-388. They share the boxing of every number, its 6-7x cost, and what C2 inlines. Chunks: runtime 4, sizes 2, natives 1, integers 1.
- O2 **The transaction check on a mutable local** (exec.2): F-12, F-40, F-358, F-374. They share the check at each use of a mutable local in a loop (R-641). Chunks: runtime 3, sizes 1.
- O3 **Forking and the range grain** (exec.3): F-19, F-350, F-356. They share the fork and join points and the grain of 16. Chunks: runtime 3.
- O4 **Walk's load check of a generic beside a plain declaration** (exec.4, landed-2.1, landed-3.11, arrays.5): F-26, F-27, F-155, F-159, F-174, F-223, F-252, F-253, F-257, F-258, F-269, F-274, F-275, F-277, F-296, F-318, F-361, F-375, F-379, F-405. They share the reading on declared domains by the No Duplicates, Return Type and Meet Rules; the h pair; R-539, R-779, R-780, R-1134, R-550. Chunks: overloading 17, integers 2, arrays 1.
- O5 **Overloading with static parameters** (spec.2, checker-2.11, checker-2.13, checker-1.16): F-27, F-44, F-49, F-50, F-75, F-80, F-142, F-174, F-223, F-252, F-257, F-274, F-296, F-361, F-376, F-405. They share the specification's 2011 rules and the checker's Return Type, positional, Meet and No Duplicates readings (R-537, R-1048). Chunks: overloading 13, comprises 1, integers 1, sizes 1.
- O6 **The value-level reading of comprises** (exec.5, checker-1.15, checker-2.3, spec.1, landed-1.12): F-29, F-46, F-62, F-72, F-76, F-121, F-145, F-171, F-175. They share R-487, R-489, R-490, R-546, R-547 and R-407: generic subtraits, the tower closure and coverage. Chunks: comprises 7, overloading 2.
- O7 **The ellipsis comprises** (checker-2.2): F-63, F-64, F-72. They share the refusal of a type that extends a trait whose comprises has ... (R-354). Chunks: comprises 2, export 1.
- O8 **Shape mismatch at dispatch** (exec.6, arrays.6): F-20, F-154. They share a product of the wrong shapes stops at dispatch (R-254). Chunks: sizes 1, arrays 1.
- O9 **The cold-cache check of library operators** (exec.7, landed-1.10): F-119, F-151, F-155, F-269, F-318. They share a program's declarations of a library operator checked only with a cold cache (R-341). Chunks: overloading 3, arrays 2.
- O10 **Instantiation exclusion: the rule and its kinds** (checker-1.5, checker-2.7, spec.4): F-21, F-44, F-47, F-48, F-67, F-129, F-131, F-167, F-184. They share what the rule compares, the Flag example (R-406) and R-414. Chunks: comprises 6, sizes 2, integers 1.
- O11 **Walk's R-416** (checker-1.6, landed-1.18): F-44, F-48, F-91, F-129, F-155, F-167, F-252. They share walk refuses two instantiations of one trait (R-416). Chunks: comprises 3, overloading 2, arrays 1, sizes 1.
- O12 **The bare Nothing** (exec.8): F-21, F-167, F-184. They share the draft's bare Nothing and the forms that exclusion refuses. Chunks: comprises 3.
- O13 **Refused examples and the alternatives to the rule** (checker-1.7, checker-1.8): F-45, F-46, F-47, F-52, F-136, F-167, F-168. They share the specification's examples that the rule refuses, the forest rule and route C. Chunks: comprises 5, sizes 1, integers 1.
- O14 **Native exceptions and helper raises** (exec.9, checker-4.11, checker-5.3, arrays.7): F-24, F-180, F-299, F-306, F-308, F-312, F-332, F-336, F-353, F-388, F-396. They share a native's raise that a catch sees, LibraryNames, division by zero. Chunks: natives 8, runtime 2, integers 1.
- O15 **The default bound Any** (exec.10, checker-4.3): F-289, F-291, F-292, F-296. They share the compile command's bound Any (Shell.java:378) and its runs. Chunks: overloading 3, export 1.
- O16 **The class loader and generic instances** (exec.11, landed-1.15): F-18, F-25, F-129, F-135. They share the first load of an instance, the lock, size descriptors, generic tasks. Chunks: sizes 4.
- O17 **The compiled numeral place** (exec.12, landed-2.5): F-118, F-340, F-347, F-348. They share one value per numeral place in a static field (R-957), component initialization. Chunks: numerals 4.
- O18 **Native wrappers** (exec.13, harness.7): F-106, F-298, F-301, F-309. They share the generated wrapper over the box classes and ForeignJava. Chunks: natives 4.
- O19 **Exits and transactions** (exec.14, landed-3.6): F-351, F-373, F-374, F-401. They share an exit out of an atomic block (R-1041, R-322). Chunks: runtime 4.
- O20 **The Java baseline** (exec.15): F-355, F-356, F-357, F-358. They share the pure-Java microGPT, its widths and its weight reader. Chunks: runtime 4.
- O21 **Library selection and the one library compiled** (exec.16, checker-5.1, checker-5.2, checker-1.2): F-9, F-34, F-288, F-293, F-296, F-336, F-352, F-353, F-381, F-388, F-390, F-396, F-404, F-410. They share FORTRESS_LIBRARY=one, the fourteen compiled to jars, the departures by row (1098, 1101, 1103, 1137). Chunks: runtime 8, natives 2, export 1, overloading 1, integers 1, harness 1. Added on 2026-12-02: F-410.
- O22 **Native bindings and their counts** (checker-1.1, checker-4.9, checker-5.5, checker-4.10): F-32, F-298, F-299, F-303, F-306, F-307, F-308, F-310, F-311, F-312, F-313, F-314, F-323, F-327, F-328, F-330, F-332, F-333, F-335. They share the 401 live bindings, the 373 that name a helper, each family's count, and that each keeps the glue's values. Chunks: natives 17, integers 1, runtime 1.
- O23 **Walk's native loader and own operations** (checker-4.8, checker-5.4): F-299, F-303, F-310, F-322, F-328, F-330, F-332, F-333, F-335. They share the carriers, OWN_OPERATIONS and the private native objects. Chunks: natives 8, runtime 1.
- O24 **Sizes at run time on the compiled path** (checker-1.3, checker-1.4): F-20, F-36, F-37, F-38, F-40, F-41, F-129. They share the descriptor of a size, dispatch on a size, and 'no optimization uses a size'. Chunks: sizes 7.
- O25 **Sizes in the checker** (checker-2.6, spec.7): F-20, F-38, F-50, F-67, F-68, F-69, F-146, F-176. They share nat and int parameters checked, 'Could not infer static argument', R-400. Chunks: sizes 7, overloading 1.
- O26 **Sizes as values and out of range** (landed-1.5, landed-1.6): F-74, F-129, F-140, F-146, F-176, F-222, F-342. They share a size's range and its arithmetic (R-962, R-675, R-767). Chunks: sizes 5, numerals 2.
- O27 **Sizes at a where clause** (landed-1.11, landed-2.10): F-121, F-129, F-140, F-146, F-176, F-181, F-222, F-251, F-270, F-377. They share the opening of where-clause variables and sizes in comprises (R-307). Chunks: sizes 5, comprises 4, classes 1.
- O28 **The checker count and the distance** (checker-1.9, checker-2.5, harness.5, checker-4.4): F-42, F-43, F-53, F-54, F-61, F-66, F-111, F-245, F-281, F-285, F-287, F-288, F-289, F-290, F-295, F-296. They share the values at the last gate, the fourteen against the twelve, how the stages run. Chunks: export 11, overloading 3, runtime 1, inference 1.
- O29 **The overloading memo** (checker-1.10, checker-2.14): F-43, F-80. They share whether the memo keeps every input or hides errors across traits. Chunks: export 1, overloading 1.
- O30 **Inference with coercion and the instance at the bounds** (checker-1.11, checker-2.9, landed-1.7, spec.3, checker-2.21, checker-2.12): F-51, F-55, F-73, F-76, F-78, F-84, F-92, F-136, F-137, F-138, F-141, F-143, F-173, F-271, F-273. They share P-48's instance, the intersection of the bounds, R-388, R-507, R-510, R-511, R-559, R-587. Chunks: inference 10, arrays 2, overloading 1, sizes 1, integers 1.
- O31 **The expected type** (checker-1.12, checker-2.18): F-56, F-87, F-221, F-364. They share the contexts that give a call its expected type. Chunks: inference 4.
- O32 **A numeral's default** (checker-1.13, checker-2.10, checker-5.12, landed-1.3, landed-2.4): F-57, F-73, F-74, F-79, F-118, F-123, F-131, F-140, F-262, F-263, F-304, F-326, F-339, F-340, F-341, F-342, F-345, F-347, F-366, F-402, F-407. They share the default where nothing fixes a type, by value under walk, through its coercion compiled. Chunks: numerals 16, integers 3, inference 1, sizes 1.
- O33 **A numeral at a call** (landed-3.1): F-57, F-58, F-139, F-341, F-342, F-349, F-366. They share the declaration that a numeral's coercion reaches (R-528). Chunks: numerals 5, runtime 1, integers 1.
- O34 **A numeral coercion's numbers and its place** (landed-3.2): F-340, F-341, F-342, F-347, F-380, F-407. They share conversion where the numeral stands. Chunks: numerals 6.
- O35 **The fold of numerals** (landed-3.13, spec.8): F-57, F-79, F-169, F-339, F-341, F-342, F-343, F-345, F-397, F-402. They share folding before the checker, digits as written, joined naturals. Chunks: numerals 9, harness 1.
- O36 **Reductions' static arguments and identities** (checker-1.14, checker-3.10, checker-5.13, checker-4.6, checker-2.16): F-57, F-58, F-59, F-60, F-81, F-85, F-144, F-159, F-220, F-221, F-228, F-229, F-264, F-285, F-364. They share SUM's identity from its static argument, the written arguments, the casts at the fallbacks. Chunks: inference 9, arrays 4, numerals 1, runtime 1.
- O37 **Reduction instantiation under walk** (landed-1.8, landed-2.3, harness.6): F-55, F-114, F-131, F-137, F-141, F-143, F-144, F-170, F-221, F-228, F-344. They share the declared type, the join, the bound and the open F-bound (R-510, R-705, R-716, R-717). Chunks: inference 9, integers 1, arrays 1.
- O38 **Intersection types and coverage** (checker-2.4, landed-3.9): F-76, F-175, F-227, F-384, F-386, F-408. They share the Meet Rule by coverage, the intersection, R-546, R-547. Chunks: comprises 3, overloading 1, sizes 1, export 1.
- O39 **R-470** (checker-2.8): F-70, F-244, F-250, F-256, F-291. They share a static argument checked against its bound, where clauses. Chunks: comprises 4, overloading 1.
- O40 **Library meets and the full check of operators** (checker-2.15, checker-3.6, checker-4.2, checker-3.12): F-81, F-82, F-245, F-259, F-276, F-277, F-278, F-281. They share every operator checked, the 191 errors split, Index. Chunks: arrays 4, overloading 3, numerals 1.
- O41 **Varargs** (checker-2.17, checker-5.10): F-86, F-315, F-320, F-352, F-390. They share ImmutableArray[\T, ZZ32\] on both sides (R-624). Chunks: runtime 3, sizes 1, classes 1.
- O42 **Override and inheritance** (checker-2.19, landed-1.17, landed-3.12): F-88, F-142, F-145, F-147, F-315, F-394, F-400. They share override, provision by inheritance, getters. Chunks: classes 3, overloading 3, sizes 1.
- O43 **The Meet Rule and cover at load** (landed-1.16): F-7, F-27, F-80, F-88, F-142, F-145, F-245. They share the cover search on both paths. Chunks: overloading 5, harness 1, classes 1.
- O44 **Ranges** (checker-2.20): F-44, F-82, F-89, F-90, F-91, F-129, F-155, F-252. They share the range kinds over ZZ32, narrowToRange, strided ranges. Chunks: arrays 4, overloading 2, comprises 1, sizes 1.
- O45 **Repairs in forms the library uses** (checker-2.22): F-83, F-84, F-85. They share one rung's repairs. Chunks: arrays 2, inference 1.
- O46 **Where clauses** (checker-3.1, arrays.9, checker-3.14): F-70, F-181, F-244, F-250, F-251, F-255, F-256, F-281, F-320. They share the three forms the checker builds (R-470, R-748, R-752, R-773, R-774). Chunks: comprises 6, classes 2, overloading 1.
- O47 **Closed traits and the element bound** (checker-3.2, arrays.1): F-90, F-94, F-151, F-227, F-229. They share the normal form's expansion and Number's case (R-686, R-687, R-688, R-689, R-690). Chunks: arrays 3, comprises 2.
- O48 **Self types** (checker-3.3, checker-5.15, landed-3.8): F-225, F-227, F-258, F-277, F-318, F-377, F-385, F-394, F-406, F-408. They share C[\X\] & X, casts of self, getters (R-713, R-786). Chunks: comprises 3, overloading 3, classes 2, sizes 1, export 1.
- O49 **Fusion and the generic distribute** (checker-3.4, landed-2.11): F-85, F-242, F-243, F-248, F-250, F-253. They share the fusion pairs, the method condition, the casts at the fallbacks. Chunks: inference 4, comprises 1, overloading 1.
- O50 **AnyList and List** (checker-3.5): F-243, F-251, F-255. They share the comprises ... where clause and conditional LexicographicOrder. Chunks: comprises 2, inference 1.
- O51 **Omitted types** (checker-3.7, checker-5.14): F-232, F-254, F-266, F-297, F-370, F-371. They share a type left out taken from the api (R-405, R-1032). Chunks: export 5, harness 1.
- O52 **The code generator at Any** (checker-3.8, checker-4.14): F-268, F-315. They share same tests, R-889. Chunks: sizes 2.
- O53 **Memos and speed** (checker-3.9): F-43, F-65, F-94, F-231, F-235, F-236, F-240. They share the memos, the 8,000-byte limit, the stage times. Chunks: export 6, comprises 1.
- O54 **String concatenation** (checker-3.11, landed-2.7): F-249, F-259, F-269, F-276, F-343. They share the || routes and depth 0. Chunks: arrays 2, numerals 2, overloading 1.
- O55 **Operator static arguments** (checker-3.13): F-39, F-267. They share an opr static parameter. Chunks: classes 2.
- O56 **The export check and abstract members** (checker-4.1, checker-2.1): F-63, F-83, F-281, F-282, F-286, F-287, F-288, F-294, F-297. They share the rule, R-834, R-839, R-842, the abstract members counted. Chunks: export 7, arrays 1, overloading 1.
- O57 **CompilerSystem** (checker-4.5): F-292, F-293, F-321. They share the fourth file of the compiler's library. Chunks: natives 2, overloading 1.
- O58 **The native helpers' typing** (checker-4.7): F-298, F-308, F-322. They share Java types read as the one library's. Chunks: natives 3.
- O59 **CHOOSE and divisors** (checker-4.12): F-305, F-314, F-316. They share R-887. Chunks: integers 2, natives 1.
- O60 **asFloat and asRR64** (checker-4.13): F-311, F-323, F-324. They share the conversions to RR64. Chunks: natives 2, integers 1.
- O61 **Unsigned transfer and printing** (checker-4.15, landed-1.4): F-118, F-308, F-313. They share R-886, unsigned printing. Chunks: numerals 1, natives 1, integers 1.
- O62 **I/O streams** (checker-5.6): F-330, F-332. They share FileWriteStream, FileNotFoundException. Chunks: natives 2.
- O63 **Candidate order and hashes** (checker-5.7, harness.8): F-76, F-108, F-232, F-334, F-354, F-377, F-396, F-408. They share the linear extension, identity hashes, order of emitted code. Chunks: export 5, overloading 1, comprises 1, runtime 1.
- O64 **The trait table and api traits** (checker-5.8): F-338, F-352, F-372, F-391. They share entries naming each trait. Chunks: classes 3, runtime 1.
- O65 **Type assumptions** (checker-5.9): F-34, F-325, F-379, F-391. They share asif at a receiver and an argument. Chunks: classes 2, runtime 1, integers 1.
- O66 **Bytecode verification** (checker-5.11): F-34, F-352, F-378, F-390, F-393, F-396, F-409. They share verify errors under the one library. Chunks: runtime 4, classes 3.
- O67 **A generic function as a value** (checker-5.16, landed-3.5): F-365, F-367. They share the arrow type that receives it, on each path. Chunks: inference 2.
- O68 **Walk's type text** (checker-5.17): F-123, F-328, F-344. They share a value's type name and ilk. Chunks: numerals 1, natives 1, inference 1.
- O69 **XXX tests and refusals** (harness.1): F-102, F-103, F-104, F-383. They share the load_ key and the XXX rule. Chunks: harness 4.
- O70 **Threads and heaps** (harness.2): F-99, F-107, F-203. They share the pin of 4 threads and testFast's 4 GB. Chunks: harness 3.
- O71 **Build and caches** (harness.3): F-17, F-100, F-381, F-404. They share the stamp rule, caches-one, the five jars. Chunks: harness 3, runtime 1.
- O72 **Step 7** (harness.4): F-97, F-109, F-203. They share the interpreter's suite on the compiled path. Chunks: runtime 2, harness 1.
- O73 **Integer rules** (landed-1.1, landed-1.2, landed-2.6, spec.6): F-24, F-124, F-125, F-126, F-132, F-172, F-261, F-263, F-299, F-305, F-313, F-314, F-316, F-327, F-331. They share shifts, overflow, powers, conversions and the specification's integer chapter (R-887). Chunks: integers 11, natives 4.
- O74 **The flat tower and Number** (landed-1.9, landed-2.9): F-79, F-131, F-139, F-151, F-168, F-227, F-323, F-324, F-366. They share RR32 a sibling, Number declares nothing (R-528). Chunks: integers 4, numerals 2, arrays 1, comprises 1, natives 1.
- O75 **Template dispatchers** (landed-1.13): F-45, F-136, F-273. They share an arm called at the dispatcher (R-496). Chunks: comprises 1, sizes 1, inference 1.
- O76 **Clause-bound names** (landed-1.14): F-71, F-134. They share a typecase or catch clause's bound name. Chunks: sizes 2.
- O77 **Wrapping operators in the prelude** (landed-1.19): F-32, F-130, F-306. They share R-348. Chunks: natives 2, integers 1.
- O78 **Walk's dispatch and inference for generic methods** (landed-2.2): F-26, F-137, F-141, F-248, F-253, F-405. They share R-1134, R-21, R-744. Chunks: overloading 3, inference 3.
- O79 **Equality** (landed-2.8): F-131, F-280, F-324, F-326, F-328, F-341, F-343, F-366, F-374. They share =/=, SEQV, Number's equality. Chunks: integers 4, numerals 3, natives 1, runtime 1.
- O80 **Char's asExprString** (landed-2.12): F-308, F-329, F-420, F-323. They share one text on both paths. Chunks: natives 2, numerals 2. Added on 2026-12-02: F-420, F-323.
- O81 **If on a non-Boolean** (landed-2.13): F-7, F-239. They share the run-time error that walk gives. Chunks: harness 2.
- O82 **Math items after a primary** (landed-3.3): F-363, F-387, F-398. They share superscript and subscript on both paths. Chunks: classes 3.
- O83 **Tuples** (landed-3.4, landed-3.15): F-58, F-89, F-91, F-291, F-369, F-378, F-393, F-398. They share tuple bindings, tuple parameters, arrays of rank 2 and 3 (R-1054, R-1056). Chunks: classes 4, arrays 2, runtime 1, overloading 1.
- O84 **Methods in a compiled class** (landed-3.7): F-88, F-325, F-354, F-372, F-399, F-400, F-409. They share inherited methods, dispatch methods, bridges. Chunks: classes 6, export 1.
- O85 **The number types as value objects** (landed-3.10, arrays.4, spec.9): F-75, F-131, F-136, F-301, F-302, F-353, F-359, F-361, F-375, F-379, F-382, F-388, F-395, F-396. They share the payload classes, the merger of the five types. Chunks: integers 5, runtime 3, overloading 2, sizes 2, natives 2.
- O86 **The sum sign at the model's lines** (landed-3.14): F-58, F-59, F-362. They share microGPT's sum lines. Chunks: runtime 1, inference 1, classes 1.
- O87 **Fill and tabulate** (arrays.3): F-49, F-158, F-264. They share at Vector and Matrix. Chunks: arrays 2, overloading 1.
- O88 **Prelude vectors** (arrays.8): F-129, F-183, F-321, F-353. They share ZZ32Vector and StringVector (R-408). Chunks: natives 2, sizes 1, runtime 1.
- O89 **Array literals** (arrays.10): F-181, F-368. They share constructs the code generator has no case for. Chunks: classes 2.
- O90 **Per-type storage** (arrays.11): F-18, F-159, F-270, F-317, F-333. They share unboxed per-type storage and decision A. Chunks: arrays 2, sizes 1, comprises 1, natives 1.
- O91 **What the draft and the restart left unwritten** (spec.5): F-166, F-169, F-319, F-371. They share the restart's standing. Chunks: harness 4.
- O92 **The POPL 2019 paper** (spec.10): F-166, F-271, F-273, F-300. They share P-48's instance rule. Chunks: inference 3, harness 1.
- O93 **Coercion resolution** (spec.11): F-272, F-349. They share choice by specificity among coerced declarations. Chunks: numerals 2.
- O95 **Witness typecase and the factories** (arrays.2): F-57, F-59, F-159, F-229. They share a factory's typecase on a witness and the Number case. Chunks: arrays 2, numerals 1, inference 1.
- O94 **R-340 and R-890** (): F-37, F-315, F-373. They share label and exit (R-340 with F-37, R-890 with F-315). Chunks: sizes 2, runtime 1.
- O96 **Spawned threads and their exceptions** (refresh 2026-12-02): F-418, F-335, F-19. They share a spawned thread under walk, `Thread`'s methods on the compiled path, and R-82. Chunks: runtime 3.
- O97 **The boolean operators' top-level form** (refresh 2026-12-02): F-403, F-411. They share the one library's top-level boolean operators, a default the curator has not decided. Chunks: integers 2.
- O98 **The cell of a compiled mutable local** (refresh 2026-12-02): F-117, F-414. They share the cell that holds a compiled mutable local at the top type, of arrow or tuple type. Chunks: runtime 1, classes 1.
- O99 **Dimensions** (refresh 2026-12-02): F-416, F-282, F-182. They share `dim` declarations: the front end, the export check and the compiled checker's refusal (R-26). Chunks: classes 1, export 1, harness 1.
- O100 **Walk's refusals at load of undeclared or cyclic names** (refresh 2026-12-02): F-403, F-416, F-419. They share what walk refuses at load that the compiled checker refuses statically. Chunks: integers 1, classes 1, overloading 1.
- O101 **Typecase tuple patterns** (refresh 2026-12-02): F-417, F-384, F-382. They share how each path binds a typecase clause's tuple pattern. Chunks: sizes 3.
- O102 **Integer division pairs and comparison values** (refresh 2026-12-02): F-421, F-312, F-306, F-92, F-21. They share `DIVREM`, `DIVMOD`, `REM`, `MOD` and `DIV` at a zero divisor; `CMP` and `LEXICO`; `Maybe`. Chunks: natives 3, arrays 1, comprises 1.

## 5. Each entry's disposition

One line for each entry, in the order of FACTS at the base. The line gives the disposition, the entry's home subject and whether it owns it; the parts that leave it, each with its head claims, the claims that serve them ("with") and the claims copied to the taking entry; the claims cut ("cut", by their kind of 2026-11-24: the reader does not need them, and `record.py set` keeps the whole earlier line in the entry's history); the defects, each a bare verdict that stays with its row's number while its description goes to the row; and the finding of the checks of 2026-11-24. "Refreshed" marks an entry of step 1, or one whose claims of the kinds detail, history or plan (step 2) or whose defects on another subject (step 3) or parts (step 4) were judged again, with its disposition of 2026-11-24 where it changed. A claim of the kind tests stays with the claims it serves.


### Execution model

- F-7 · stays as it is: "walk: no static checking" (owner).
- F-9 · split: keeps "the compiled runtime: the one library on the compiled path" (owner F-396) · parts: "walk: no static checking" (6 with 7) to F-7 · defects: R-69 (4); no row named (6); R-833 (7) · refreshed (was rewritten).
- F-11 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner) · defects: R-305 (5) · refreshed.
- F-12 · stays as it is: "the compiled runtime: boxing and the cost of loops" (owner F-11) · refreshed (was split).
- F-17 · rewritten in place: "the tools: the build and the caches" (owner F-100) · defects: no row named (1) · refreshed.
- F-18 · rewritten in place: "the compiled runtime: the class loader's instances" (owner) · cut: plan 7 · refreshed (was split).
- F-19 · split: keeps "the specification: implicit parallelism" (owner) · parts: "the code generator: forking and the range grain" (4, 5, 7 with 6, 8-11) to F-350 · defects: R-982, R-987 (6) · check: unsettled, to investigate · refreshed (was rewritten).
- F-20 · rewritten in place: "walk: sizes" (owner) · defects: R-23 (5); R-254 (6) · check: unsettled, to investigate · refreshed (was split).
- F-21 · stays as it is: "both paths: the bare Nothing" (owner) · refreshed (was split).
- F-22 · rewritten in place: "both paths: an api and a component of another name" (owner) · cut: detail 4; plan 7 · defects: R-320 (1); R-320 (5) · refreshed.
- F-23 · rewritten in place: "both paths: source spans of comments" (owner) · defects: R-359 (1) · refreshed.
- F-24 · stays as it is: "both paths: exceptions that native helpers raise" (owner F-336) · refreshed (was split).
- F-25 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · cut: history 4 · refreshed (was split).
- F-26 · rewritten in place: "walk: dispatch on declared domains" (owner) · defects: no row named (5); R-1134 (6); R-478 (9).
- F-27 · rewritten in place: "walk: the load check of a family's cover" (owner) · defects: R-539 (7) · check: cites a thing that is gone.
- F-28 · rewritten in place: "walk: static-argument inference" (owner F-141) · defects: no row named (3) · refreshed.
- F-29 · rewritten in place: "walk: comprises clauses" (owner) · cut: plan 7 · defects: R-551, R-597 (4); R-598 (5); R-595, R-596 (6) · refreshed (was split).
- F-269 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · cut: detail 4; history 3 · defects: R-342 (1); R-341 (2); R-342 (5) · refreshed.
- F-291 · rewritten in place: "the checker: the default bound Any" (owner F-296) · defects: R-339 (2); R-1056 (3); R-470 (8) · refreshed.
- F-301 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the compiled runtime: boxing and the cost of loops" (6 with 7) to F-11, copying 8 · cut: history 4 · check: cites a thing that is gone · check: see its claims file · refreshed.
- F-302 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner F-11) · check: cites a thing that is gone · refreshed.
- F-348 · rewritten in place: "the compiled runtime: component initialization and top-level variables" (owner) · cut: history 8 · check: unsettled, to investigate · refreshed.
- F-350 · rewritten in place: "the code generator: forking and the range grain" (owner) · defects: R-982 (4).
- F-351 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner) · defects: R-984 (7) · check: cites a thing that is gone · refreshed (was split).
- F-355 · stays as it is: "the model program: the Java baseline and the weight reader" (owner) · refreshed (was rewritten).
- F-356 · stays as it is: "the code generator: forking and the range grain" (owner F-350) · refreshed (was rewritten).
- F-357 · rewritten in place: "the model program: the Java baseline and the weight reader" (owner F-355) · defects: no row named (1) · refreshed.
- F-358 · rewritten in place: "the compiled runtime: boxing and the cost of loops" (owner F-11) · defects: R-641 (5) · refreshed.
- F-395 · stays as it is: "walk: loading native helpers and its own operations" (owner F-299) · refreshed (was rewritten).
- F-418 · stays as it is: "walk: spawned threads and their exceptions" (owner) · defects: R-82 (3) · check: see its claims file · new since 2026-11-24.

### The checker and the one library

- F-32 · rewritten in place: "the library: native bindings and their counts" (owner) · cut: history 3, 4 · check: cites a thing that is gone · refreshed.
- F-34 · stays as it is: "the code generator: what it refuses against the one library" (owner) · refreshed (was split).
- F-35 · rewritten in place: "the library: dead sizes in FortressLibrary's api" (owner) · cut: history 5 · defects: no row named (6) · refreshed (was split).
- F-36 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: no row named (2) · refreshed (was split).
- F-37 · split: keeps "the compiled runtime: sizes at run time" (owner F-129) · parts: "both paths: typecase and its bound names" (3) to F-382 · defects: R-340 (3) · refreshed (was rewritten).
- F-38 · stays as it is: "the compiled runtime: sizes at run time" (owner F-129) · refreshed (was split).
- F-39 · rewritten in place: "both paths: operator static parameters" (owner) · defects: R-1157 (9) · check: cites a thing that is gone, unsettled, to investigate · check: see its claims file · refreshed.
- F-40 · merged into F-129: its present claims 2 and 8 are F-129's; the rest is a measurement of designs not built · cut: detail 3, 4; history 1 · refreshed.
- F-41 · stays as it is: "the compiled runtime: sizes at run time" (owner F-129) · refreshed (was split).
- F-42 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · cut: property 2, 3 · check: cites a thing that is gone.
- F-43 · stays as it is: "the checker: speed, memos and memory" (owner F-65) · refreshed (was rewritten).
- F-44 · rewritten in place: "the checker: instantiation exclusion" (owner) · defects: R-416 (4); R-458 (7) · check: cites a thing that is gone · refreshed.
- F-45 · stays as it is: "the specification: instantiation exclusion and the examples it refuses" (owner F-167).
- F-46 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · defects: no row named (5) · refreshed.
- F-47 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · defects: R-331 (4); R-404 (6).
- F-48 · rewritten in place: "the checker: instantiation exclusion" (owner F-44) · defects: R-406 (2); R-414 (3) · refreshed.
- F-49 · rewritten in place: "walk: dispatch on declared domains" (owner F-26) · check: cites a thing that is gone · refreshed (was split).
- F-50 · stays as it is: "the checker: the overloading rules" (owner F-75).
- F-51 · merged into F-73: one case of F-73's inference with coercion · refreshed.
- F-52 · stays as it is: "the specification: instantiation exclusion and the examples it refuses" (owner F-167) · refreshed (was split).
- F-53 · rewritten in place: "the gate: the values of the checker count and the distance" (owner) · check: beyond its support · check: see its claims file · refreshed.
- F-54 · merged into F-53: it repeats F-53.
- F-55 · merged into F-73: it repeats F-73 and F-137 · defects: R-510 (4).
- F-56 · merged into F-87: one context of F-87's list · refreshed.
- F-57 · merged into F-342: its claims repeat F-341, F-342 and F-79 · defects: no row named (5) · check: unsettled, to investigate · refreshed.
- F-58 · rewritten in place: "the model program: under the compiled checker" (owner) · cut: detail 4; history 8 · check: unsettled, to investigate · refreshed.
- F-59 · rewritten in place: "the library: reductions, their identities and static arguments" (owner) · check: cites a thing that is gone.
- F-60 · stays as it is: "the library: reductions, their identities and static arguments" (owner F-59).
- F-61 · rewritten in place: "the repository: the steps to the switch-over" (owner) · cut: history 1, 4; plan 2 · refreshed.
- F-62 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29 · defects: R-595, R-596 (3); R-407 (4) · refreshed (was rewritten).
- F-63 · rewritten in place: "the library: the api's members against its components" (owner F-286) · check: false today, false today, cites a thing that is gone, unsettled, to investigate, unsettled, to investigate, cites a thing that is gone, unsettled, to investigate · refreshed (was split).
- F-64 · rewritten in place: "the checker: comprises clauses and closed traits" (owner F-72) · defects: R-354 (1) · refreshed (was split).
- F-65 · rewritten in place: "the checker: speed, memos and memory" (owner) · check: cites a thing that is gone · refreshed.
- F-66 · not about the tree: the gate's procedure · check: false today, cites a thing that is gone · refreshed.
- F-67 · rewritten in place: "the checker: sizes" (owner) · defects: R-406 (4) · check: false today · refreshed.
- F-68 · stays as it is: "the checker: sizes" (owner F-67) · refreshed (was rewritten).
- F-69 · rewritten in place: "the checker: sizes" (owner F-67) · defects: R-400 (2); R-446 (3).
- F-70 · rewritten in place: "the checker: written static arguments against their bounds" (owner) · defects: R-470 (2) · refreshed (was split).
- F-71 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-460 (1); R-460 (2).
- F-72 · rewritten in place: "the checker: comprises clauses and closed traits" (owner) · defects: R-487 (3); R-489 (4); R-490 (5).
- F-73 · split: keeps "the checker: static-argument inference" (owner) · parts: "the checker: choice among a call's declarations" (3) to F-408; "the checker: numeral defaults and types" (5) to F-342 · defects: R-507 (6); R-506 (7) · refreshed.
- F-74 · merged into F-341: claims 1 and 2 repeat F-341 · cut: history 5 · defects: R-962 (4) · refreshed.
- F-75 · rewritten in place: "the checker: the overloading rules" (owner) · defects: R-1048 (7) · check: false today · refreshed (was split).
- F-76 · split: keeps "the checker: the overloading rules" (owner F-75) · parts: "the code generator: casts of self and intersection receivers" (6) to F-377; "the checker: comprises clauses and closed traits" (7) to F-72 · defects: R-546 (3); R-559 (6); R-487 (7); R-547 (8) · check: a ledger row's status disagrees · refreshed (was rewritten).
- F-77 · rewritten in place: "the checker: the overloading rules" (owner F-75) · defects: R-555, R-589 (4) · check: a ledger row's status disagrees · refreshed.
- F-78 · rewritten in place: "the checker: static-argument inference" (owner F-73) · defects: R-559 (6) · check: cites a thing that is gone · refreshed.
- F-79 · split: keeps "the library: the numeral types" (owner) · parts: "the checker: numeral defaults and types" (4) to F-342 · refreshed.
- F-80 · rewritten in place: "the checker: the overloading rules" (owner F-75) · defects: R-570 (4) · refreshed (was split).
- F-81 · rewritten in place: "the library: declarations on the meet, and the Index bound" (owner) · cut: history 5, 6 · refreshed (was split).
- F-82 · split: keeps "the library: declarations on the meet, and the Index bound" (owner F-81) · parts: "the library: ranges" (4) to F-133, copying 5 · refreshed.
- F-83 · rewritten in place: "the library: strings and their concatenation" (owner) · defects: R-609 (7) · refreshed.
- F-84 · rewritten in place: "the library: result-only type parameters" (owner) · cut: history 2 · refreshed (was split).
- F-85 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: history 5 · defects: R-632 (2) · refreshed.
- F-86 · rewritten in place: "the code generator: varargs" (owner F-390) · defects: R-604 (3).
- F-87 · rewritten in place: "the checker: the expected type" (owner) · check: cites a thing that is gone.
- F-88 · stays as it is: "the checker: inheritance, override and getters" (owner).
- F-89 · stays as it is: "the library: ranges" (owner F-133).
- F-90 · split: keeps "the library: the array element bound and algebra" (owner F-151) · parts: "the library: ranges" (6) to F-133, copying 9, 10; "the library: strings and their concatenation" (7) to F-83, copying 10; "the library: the flat number types" (8) to F-131, copying 10 · defects: R-661 (6) · check: false today, cites a thing that is gone · refreshed (was rewritten).
- F-91 · rewritten in place: "the library: ranges" (owner F-133) · defects: R-416 (2); no row named (4) · refreshed.
- F-92 · rewritten in place: "the library: order on tuples and comparison values" (owner) · defects: R-511 (3) · refreshed.
- F-93 · rewritten in place: "the library: generators and their sizes" (owner) · check: beyond its support.
- F-94 · merged into F-227: the followups merged it into F-227 · parts: "the checker: speed, memos and memory" (3) to F-65 · cut: history 2 · check: false today · refreshed.
- F-220 · merged into F-285: one line of the library that F-285 and F-228 cover · cut: property 2.
- F-221 · rewritten in place: "the checker: the expected type" (owner F-87) · defects: R-705 (5) · refreshed.
- F-225 · split: keeps "the checker: self types and intersections" (owner) · parts: "the code generator: casts of self and intersection receivers" (11, 12) to F-377, copying 15 · defects: R-1094 (2); R-1094 (5) · refreshed.
- F-226 · stays as it is: "the checker: inheritance, override and getters" (owner F-88).
- F-227 · rewritten in place: "the checker: comprises clauses and closed traits" (owner F-72) · cut: history 5 · defects: R-712 (4); R-713 (6) · check: false today · refreshed.
- F-231 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · cut: history 4 · refreshed.
- F-232 · rewritten in place: "both paths: deterministic order" (owner) · defects: R-430 (5).
- F-233 · stays as it is: "the code generator: local functions" (owner F-320).
- F-235 · rewritten in place: "the checker: speed, memos and memory" (owner F-65) · check: beyond its support · refreshed.
- F-236 · stays as it is: "the gate: the method-size guard" (owner) · refreshed (was rewritten).
- F-237 · rewritten in place: "the checker: well-formedness errors" (owner) · cut: property 6 · defects: R-776 (3) · check: beyond its support · refreshed.
- F-240 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · cut: detail 4; history 2, 3, 5 · refreshed.
- F-242 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: history 7 · refreshed.
- F-243 · merged into F-242: the history of the fusion pairs that F-242 holds · cut: history 1, 6 · refreshed.
- F-244 · merged into F-250: a summary of F-250, F-251, F-255 and F-256 · cut: plan 5 · defects: R-773 (2); R-751, R-752, R-775 (6) · refreshed.
- F-245 · merged into F-281: its lasting claim, every operator checked, is F-281's; the rest is the breakdown of one run · cut: detail 4; history 1, 3, 6 · defects: R-611 (5) · check: beyond its support · refreshed.
- F-250 · rewritten in place: "the checker: where clauses and conditional extension" (owner) · cut: history 5 · defects: R-470 (3) · refreshed.
- F-251 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 7 · defects: R-752 (5) · check: false today · refreshed (was split).
- F-254 · merged into F-370: F-370 owns the wider rule · cut: history 5 · check: unsettled, to investigate · refreshed.
- F-255 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 9 · defects: R-781 (3); R-773 (5); R-774 (6); no row named (7) · check: unsettled, to investigate · refreshed (was split).
- F-256 · rewritten in place: "the checker: where clauses and conditional extension" (owner F-250) · cut: history 9 · defects: no row named (3); R-470 (6); R-777 (7); R-778 (8) · refreshed.
- F-265 · rewritten in place: "the checker: the default bound Any" (owner F-296) · defects: R-471 (2) · check: beyond its support, unsettled, to investigate · refreshed.
- F-266 · rewritten in place: "the checker: the export check and types taken from the api" (owner F-282) · cut: history 3 · defects: R-405 (4); R-1032 (5) · check: a ledger row's status disagrees · refreshed (was split).
- F-267 · rewritten in place: "the checker: inheritance, override and getters" (owner F-88) · defects: no row named (1) · check: unsettled, to investigate, cites a thing that is gone · refreshed (was split).
- F-268 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1158 (3) · check: cites a thing that is gone, false today · check: see its claims file · refreshed.
- F-276 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · cut: detail 4; history 3 · defects: R-342 (5) · check: a ledger row's status disagrees · refreshed.
- F-277 · rewritten in place: "the checker: the overloading rules" (owner F-75) · cut: history 6 · defects: R-786 (7); R-713 (8) · check: cites a thing that is gone · refreshed.
- F-278 · rewritten in place: "the library: declarations on the meet, and the Index bound" (owner F-81) · cut: history 3 · defects: R-805 (7); R-806 (8) · refreshed.
- F-281 · split: keeps "the checker: the overloading rules" (owner F-75) · parts: "the checker: the export check and types taken from the api" (4) to F-282; "the checker: imports" (5-7) to a new entry; "the checker: where clauses and conditional extension" (8) to F-250 · cut: property 2, 10 · defects: R-813 (6); R-814 (7) · refreshed.
- F-282 · split: keeps "the checker: the export check and types taken from the api" (owner) · parts: "the library: the api's members against its components" (5 with 6-8) to F-286, copying 10, 11 · defects: R-26 (13) · refreshed.
- F-285 · rewritten in place: "the library: reductions, their identities and static arguments" (owner F-59) · cut: detail 4 · defects: R-1159 (10) · check: false today · check: see its claims file · refreshed (was split).
- F-286 · rewritten in place: "the library: the api's members against its components" (owner) · check: cites a thing that is gone · check: see its claims file · refreshed.
- F-287 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2 with 4) to F-286, copying 7, 8 · defects: R-834 (5); R-835, R-836 (6) · refreshed.
- F-288 · split: keeps "the gate: how the count and distance stages run" (owner F-111) · parts: "the library: the api's members against its components" (4 with 5) to F-286, copying 7, 8 · cut: property 2 · refreshed.
- F-289 · merged into F-111: the setting of the stages that F-111 describes · cut: history 3 · refreshed.
- F-290 · rewritten in place: "the checker: errors outside the distance" (owner) · defects: R-830 (3) · refreshed.
- F-292 · merged into F-296: one run under F-296's bound · cut: history 1-3 · check: cites a thing that is gone, false today · refreshed.
- F-293 · stays as it is: "the repository: CompilerSystem and the compiler's prelude" (owner) · refreshed (was split).
- F-294 · stays as it is: "the specification: the export rule" (owner) · defects: R-844 (4); R-834 (7) · refreshed (was rewritten).
- F-296 · rewritten in place: "the checker: the default bound Any" (owner) · defects: R-339, R-832 (7) · check: false today · refreshed.
- F-297 · split: keeps "the checker: the export check and types taken from the api" (owner F-282) · parts: "the library: the api's members against its components" (2) to F-286, copying 8 · cut: detail 6 · defects: R-841 (7) · refreshed.
- F-298 · rewritten in place: "the code generator: builtinPrimitive bodies and native wrappers" (owner) · defects: R-849, R-865, R-884 (6); R-882, R-883 (7) · check: a ledger row's status disagrees · refreshed (was split).
- F-299 · split: keeps "walk: loading native helpers and its own operations" (owner) · parts: "the library: native bindings and their counts" (2 with 10) to F-32, copying 12 · cut: detail 9 · defects: R-551, R-846, R-864 (8) · check: false today · refreshed.
- F-303 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5 · refreshed (was split).
- F-306 · split: keeps "the library: native bindings of the number types" (owner F-323) · parts: "the library: integer division and division by zero" (3 with 6) to F-312, copying 8, 9 · defects: R-348 (5) · refreshed.
- F-307 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: property 6 · defects: R-857 (5) · check: cites a thing that is gone, settled at the base: `NamingCzar.java:372-383`. · refreshed (was split).
- F-308 · split: keeps "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · parts: "the library: native bindings of the number types" (2 with 5, 7) to F-323, copying 9, 10; "the library: integer division and division by zero" (6) to F-312, copying 9 · defects: R-885, R-886 (3) · refreshed.
- F-309 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · refreshed (was rewritten).
- F-310 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 4 · refreshed (was split).
- F-311 · rewritten in place: "the library: native bindings of the number types" (owner F-323) · cut: detail 5; history 4 · refreshed.
- F-312 · split: keeps "the library: integer division and division by zero" (owner) · parts: "the library: native bindings of the number types" (1 with 3, 6) to F-323, copying 7, 8 · refreshed.
- F-313 · stays as it is: "the library: integer conversions" (owner F-331) · defects: R-886 (5) · refreshed (was split).
- F-314 · stays as it is: "the library: native bindings of the number types" (owner F-323) · defects: R-75 (4) · refreshed (was rewritten).
- F-315 · split: keeps "the code generator: try, forbid and modifiers" (owner) · parts: "the compiled runtime: the class loader's instances" (6) to F-268, copying 10 · cut: property 1 · defects: R-890 (3); no row named (6) · check: cites a thing that is gone · refreshed.
- F-320 · rewritten in place: "the code generator: local functions" (owner) · defects: R-304 (3) · refreshed.
- F-321 · split: keeps "the checker: the types of native helpers" (owner) · parts: "the repository: CompilerSystem and the compiler's prelude" (5) to F-293 · defects: no row named (2) · check: see its claims file · refreshed.
- F-322 · rewritten in place: "the checker: the types of native helpers" (owner F-321) · defects: no row named (3) · refreshed (was split).
- F-323 · stays as it is: "the library: native bindings of the number types" (owner) · refreshed (was rewritten).
- F-325 · rewritten in place: "both paths: type assumptions" (owner) · defects: R-818 (6); R-818 (7); R-919, R-922 (8) · refreshed.
- F-327 · stays as it is: "the library: native bindings of the number types" (owner F-323) · refreshed (was split).
- F-328 · split: keeps "walk: loading native helpers and its own operations" (owner F-299) · parts: "both paths: a value's printed form and type name" (3, 4) to F-123 · refreshed.
- F-330 · merged into F-332: the writer's twin of F-332's reader, one case of its subject; its two mechanism claims go with it · cut: detail 8 · refreshed.
- F-332 · stays as it is: "the library: I/O streams" (owner) · refreshed (was split).
- F-333 · split: keeps "the library: array stores" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (4) to F-351 · defects: R-466 (7) · refreshed.
- F-334 · rewritten in place: "the checker: choice among a call's declarations" (owner F-408) · cut: property 6 · refreshed.
- F-335 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-82 (6) · refreshed (was split).
- F-336 · stays as it is: "both paths: exceptions that native helpers raise" (owner) · refreshed (was rewritten).
- F-337 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · refreshed (was rewritten).
- F-338 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: history 3 · refreshed.
- F-342 · split: keeps "the checker: numeral defaults and types" (owner) · parts: "the checker: sizes" (6) to F-67, copying 10, 11 · defects: R-963 (9) · refreshed.
- F-344 · stays as it is: "walk: static-argument inference" (owner F-141) · refreshed (was split).
- F-352 · merged into F-396: a probe whose present half F-396 owns · parts: "the code generator: the classes of traits and objects" (8) to F-372 · cut: detail 3; history 1, 4-6, 10, 11 · defects: R-866, R-874, R-942, R-993, R-994, R-995 (7) · refreshed.
- F-353 · merged into F-381: a probe in a scratch tree whose present half F-381 and F-396 own; what stays true goes to F-381 · cut: history 1, 3-5, 11; property 7 · refreshed.
- F-364 · rewritten in place: "the checker: the expected type" (owner F-87) · defects: R-1008 (6); R-1007 (7); R-1015 (8) · refreshed (was split).
- F-365 · split: keeps "the checker: the expected type" (owner F-87) · parts: "the checker: speed, memos and memory" (7) to F-65 · defects: R-1009, R-1010 (9); R-1012, R-1013 (10) · refreshed.
- F-370 · rewritten in place: "the checker: the export check and types taken from the api" (owner F-282) · defects: R-841 (4); R-405 (6); R-1032 (7) · check: a ledger row's status disagrees · refreshed.
- F-376 · rewritten in place: "the code generator: template dispatchers and generic arms" (owner F-136) · defects: R-699 (3) · refreshed (was split).
- F-381 · stays as it is: "the compiled runtime: the one library on the compiled path" (owner F-396).
- F-390 · rewritten in place: "the code generator: varargs" (owner) · defects: no row named (2); R-1086 (5); R-1085 (6); R-1098 (10) · check: a ledger row's status disagrees · refreshed (was split).
- F-391 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "both paths: type assumptions" (4, 5) to F-325 · defects: R-1088 (5) · refreshed.
- F-392 · rewritten in place: "the code generator: generic methods on a type-variable receiver" (owner) · defects: R-1093 (3) · refreshed.
- F-393 · rewritten in place: "the code generator: bytecode verification and local scope" (owner) · cut: detail 6; history 2 · defects: R-1054 (5) · check: a ledger row's status disagrees · refreshed.
- F-394 · rewritten in place: "the checker: inheritance, override and getters" (owner F-88) · defects: R-1094 (3); R-1097 (4); R-375, R-1097 (5); R-1095 (7) · refreshed.
- F-396 · split: keeps "the compiled runtime: the one library on the compiled path" (owner) · parts: "the checker: choice among a call's declarations" (14) to F-408 · cut: property 6 · defects: R-1098 (7); R-1137 (11); R-643, R-1138 (12); R-1140 (13); R-1149 (17); R-1151 (18) · check: beyond its support, false today, beyond its support, beyond its support, a ledger row's status disagrees · check: see its claims file · refreshed.
- F-408 · rewritten in place: "the checker: choice among a call's declarations" (owner) · defects: R-1136, R-1143, R-1145 (3); R-1136 (7).
- F-409 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · defects: no row named (6) · refreshed.
- F-410 · rewritten in place: "the compiled runtime: the one library on the compiled path" (owner F-396) · cut: pointer 6 · new since 2026-11-24.

### The harness and the gate

- F-97 · rewritten in place: "the gate: step 7, the interpreter's suite compiled" (owner) · cut: history 4 · refreshed.
- F-98 · rewritten in place: "the harness: check keys" (owner) · defects: no row named (3) · refreshed.
- F-99 · rewritten in place: "the gate: threads, heaps and JVMs" (owner) · defects: R-640 (4).
- F-100 · rewritten in place: "the tools: the build and the caches" (owner) · check: false today, false today, false today · refreshed.
- F-101 · stays as it is: "the tools: the build and the caches" (owner F-100).
- F-102 · rewritten in place: "the harness: XXX tests and refusals at load" (owner) · check: beyond its support · refreshed.
- F-103 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102).
- F-104 · split: keeps "the harness: XXX tests and refusals at load" (owner F-102) · parts: "the harness: check keys" (1) to F-98 · refreshed.
- F-105 · stays as it is: "the gate: testSystem's shards" (owner).
- F-106 · stays as it is: "the code generator: builtinPrimitive bodies and native wrappers" (owner F-298) · defects: R-368 (3) · refreshed (was rewritten).
- F-107 · rewritten in place: "the gate: threads, heaps and JVMs" (owner F-99) · cut: history 7 · defects: R-67 (2) · refreshed.
- F-108 · rewritten in place: "both paths: deterministic order" (owner F-232) · defects: R-430 (1) · refreshed (was split).
- F-109 · stays as it is: "the code generator: what it refuses against the one library" (owner F-34) · check: false today · check: see its claims file · refreshed (was split).
- F-111 · rewritten in place: "the gate: how the count and distance stages run" (owner) · check: false today, cites a thing that is gone · refreshed.
- F-112 · not about the tree: the skill's `tests-writing.md` gives the rule · cut: history 5 · refreshed.
- F-113 · stays as it is: "the harness: another build's caches" (owner).
- F-114 · rewritten in place: "the harness: the specification's examples" (owner) · defects: R-424 (4) · check: false today, unsettled, to investigate · check: see its claims file · refreshed (was split).
- F-203 · stays as it is: "the gate: threads, heaps and JVMs" (owner F-99) · refreshed (was split).
- F-234 · not about the tree: how workers run commands, one measurement · refreshed.
- F-283 · rewritten in place: "the harness: the team's demos outside the gate" (owner) · defects: R-986 (4); R-817 (5) · refreshed.
- F-295 · rewritten in place: "the gate: how the count and distance stages run" (owner F-111) · defects: no row named (4) · refreshed.
- F-354 · rewritten in place: "both paths: deterministic order" (owner F-232) · defects: R-996 (2) · check: beyond its support · refreshed.
- F-383 · stays as it is: "the harness: XXX tests and refusals at load" (owner F-102) · defects: R-1160 (2) · refreshed.
- F-404 · stays as it is: "the tools: the build and the caches" (owner F-100) · refreshed (was rewritten).

### Landed semantics

- F-117 · stays as it is: "the compiled runtime: the cells of mutable variables and var fields" (owner F-374).
- F-118 · split: keeps "the code generator: numeral constants" (owner F-340) · parts: "both paths: a value's printed form and type name" (7) to F-123 · defects: no row named (3) · refreshed.
- F-119 · stays as it is: "the library: the scalar extension" (owner) · refreshed (was split).
- F-120 · stays as it is: "the compiled runtime: component initialization and top-level variables" (owner F-348).
- F-121 · merged into F-62: one clause, AnyIntegral's comprises, whose present reading F-62 holds · defects: R-831 (4); no row named (5) · refreshed.
- F-122 · stays as it is: "the library: rounding of floats" (owner) · refreshed (was split).
- F-123 · rewritten in place: "both paths: a value's printed form and type name" (owner) · defects: R-321 (3); R-363 (4) · refreshed (was split).
- F-124 · split: keeps "the library: integer shifts" (owner) · parts: "the library: integer conversions" (2) to F-331; "the library: fixed-width overflow" (4, 5 with 6) to F-132 · refreshed.
- F-125 · merged into F-124: walk's twin of F-124, in the same words.
- F-126 · stays as it is: "the library: integer shifts" (owner F-124) · refreshed (was rewritten).
- F-128 · rewritten in place: "walk: coercion at its type checks" (owner) · defects: R-387 (3); R-513 (4); R-395 (5); R-1083 (6); R-1084 (7); no row named (8).
- F-129 · split: keeps "the compiled runtime: sizes at run time" (owner) · parts: "the code generator: template dispatchers and generic arms" (10) to F-136 · defects: R-962 (5); R-1173 (7); R-408 (9); R-414 (11); R-416 (12) · check: a ledger row's status disagrees · refreshed.
- F-130 · stays as it is: "the library: wrapping operators" (owner) · defects: R-348 (3); R-700 (4) · refreshed (was rewritten).
- F-131 · split: keeps "the library: the flat number types" (owner) · parts: "walk: reduction instantiation" (9, 10) to F-228 · defects: R-436 (10) · refreshed.
- F-132 · rewritten in place: "the library: fixed-width overflow" (owner) · defects: R-453 (5); R-523, R-524, R-525 (6) · refreshed.
- F-133 · rewritten in place: "the library: ranges" (owner) · defects: R-479, R-481, R-514 (4); R-480 (5); R-522 (8).
- F-134 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-340, R-498 (3); no row named (5).
- F-135 · stays as it is: "the code generator: template dispatchers and generic arms" (owner F-136) · refreshed (was split).
- F-136 · rewritten in place: "the code generator: template dispatchers and generic arms" (owner) · cut: history 8 · defects: no row named (3); no row named (4); R-499 (5); R-495 (6); R-496 (7) · refreshed.
- F-137 · rewritten in place: "walk: static-argument inference" (owner F-141) · defects: R-509 (5); R-510, R-511 (6); no row named (7) · refreshed.
- F-138 · rewritten in place: "the library: integer MIN and MAX" (owner) · defects: R-442 (5) · check: a ledger row's status disagrees.
- F-139 · rewritten in place: "the library: the flat number types" (owner F-131) · defects: R-387 (3); R-528 (4); R-529 (5) · refreshed.
- F-140 · split: keeps "the checker: sizes" (owner F-67) · parts: "walk: sizes" (4, 8, 11) to F-20 · cut: plan 10 · defects: R-675 (6); R-527 (8); R-962 (9); no row named (11) · refreshed.
- F-141 · split: keeps "walk: static-argument inference" (owner) · parts: "walk: reduction instantiation" (6, 7) to F-228 · cut: plan 14 · defects: R-591, R-616 (10); R-612 (11); R-587 (12); R-589 (13) · refreshed.
- F-142 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-611 (4) · refreshed.
- F-143 · merged into F-141: the exception, an F-bounded parameter left open, of F-141's rule; its reduction claims go to F-228 · parts: "walk: reduction instantiation" (2, 3) to F-228 · defects: R-716 (3); R-663 (4); R-825 (6) · refreshed.
- F-144 · split: keeps "walk: reduction instantiation" (owner F-228) · parts: "the library: reductions, their identities and static arguments" (1, 4) to F-59 · defects: R-665 (3) · check: a ledger row's status disagrees · refreshed.
- F-145 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-665 (4); R-728 (5); R-725 (7) · refreshed (was split).
- F-146 · rewritten in place: "the checker: sizes" (owner F-67) · defects: R-683 (5); R-767 (6); R-675 (7) · refreshed.
- F-147 · rewritten in place: "walk: the load check of a family's cover" (owner F-27) · defects: R-693 (6).
- F-148 · stays as it is: "walk: where clauses and conditional extension" (owner) · refreshed (was rewritten).
- F-222 · rewritten in place: "walk: sizes" (owner F-20) · defects: R-675 (4) · refreshed.
- F-228 · rewritten in place: "walk: reduction instantiation" (owner) · defects: R-716 (8); R-717 (9); R-510, R-705 (10) · refreshed (was split).
- F-230 · stays as it is: "the library: IntMap's union" (owner) · refreshed (was rewritten).
- F-239 · rewritten in place: "walk: if conditions" (owner) · defects: R-746 (5).
- F-248 · merged into F-242: a probe of the generic distribute beside F-242's fusion pairs · defects: R-21 (3); R-744 (5) · refreshed.
- F-249 · rewritten in place: "the library: strings and their concatenation" (owner F-83) · cut: history 6 · refreshed.
- F-252 · split: keeps "walk: the load check of a generic beside a plain declaration" (owner) · parts: "walk: dispatch on declared domains" (17) to F-26 · defects: no row named (5); R-416 (11); R-539 (13) · check: beyond its support, beyond its support · refreshed.
- F-253 · rewritten in place: "walk: dispatch on declared domains" (owner F-26) · defects: R-1134 (3); no row named (8).
- F-257 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-539, R-779 (5).
- F-258 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-786 (6); R-787 (7); R-788 (8) · refreshed (was split).
- F-259 · split: keeps "both paths: extends Any as Object" (owner) · parts: "both paths: a value's printed form and type name" (4-6) to F-123 · refreshed.
- F-261 · merged into F-331: a consequence of F-331 and F-263 · parts: "the library: integer powers" (2 with 3) to F-263 · defects: no row named (3) · refreshed.
- F-262 · stays as it is: "both paths: the fold of numerals" (owner F-339) · refreshed (was split).
- F-263 · rewritten in place: "the library: integer powers" (owner) · defects: R-441 (8); R-523 (9) · refreshed.
- F-270 · split: keeps "the checker: comprises clauses and closed traits" (owner F-72) · parts: "walk: comprises clauses" (4) to F-29, copying 9 · defects: R-1173 (6); R-682 (7) · check: cites a thing that is gone · refreshed.
- F-274 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: no row named (2) · refreshed (was split).
- F-275 · stays as it is: "walk: the load check of a generic beside a plain declaration" (owner F-252) · refreshed (was split).
- F-280 · rewritten in place: "the library: equality and equivalence" (owner) · defects: R-807 (2).
- F-304 · merged into F-340: it says nothing that F-79 and F-340 do not · refreshed.
- F-305 · stays as it is: "the library: GCD, LCM and CHOOSE" (owner F-316) · refreshed (was rewritten).
- F-316 · rewritten in place: "the library: GCD, LCM and CHOOSE" (owner) · cut: plan 9 · defects: R-334, R-337, R-385 (7) · refreshed (was split).
- F-318 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · cut: history 5 · defects: R-999 (6); R-893 (7); R-894 (8) · refreshed.
- F-324 · split: keeps "the library: the flat number types" (owner F-131) · parts: "the library: equality and equivalence" (4 with 5) to F-280, copying 7 · refreshed.
- F-326 · rewritten in place: "the library: equality and equivalence" (owner F-280) · defects: R-908 (4); R-923 (7) · refreshed (was split).
- F-329 · stays as it is: "both paths: character literals and Char's asExprString" (owner) · refreshed (was rewritten).
- F-331 · rewritten in place: "the library: integer conversions" (owner) · defects: R-349 (7) · refreshed.
- F-339 · stays as it is: "both paths: the fold of numerals" (owner) · refreshed (was rewritten).
- F-340 · rewritten in place: "the code generator: numeral constants" (owner) · defects: R-957 (6) · refreshed.
- F-341 · stays as it is: "walk: a numeral's type at its place" (owner) · refreshed (was split).
- F-343 · stays as it is: "both paths: string literals and their identity" (owner) · defects: no row named (4) · check: see its claims file · refreshed (was rewritten).
- F-347 · rewritten in place: "the code generator: numeral constants" (owner F-340) · defects: R-957 (5) · refreshed (was split).
- F-349 · stays as it is: "walk: choice among declarations by coercion" (owner) · refreshed (was split).
- F-362 · rewritten in place: "both paths: the sum and product signs and operator headers" (owner) · defects: R-42 (4) · refreshed (was split).
- F-363 · rewritten in place: "both paths: math items after a primary" (owner) · defects: no row named (9); R-1163 (14) · check: see its claims file · refreshed (was split).
- F-366 · split: keeps "both paths: a numeral at a call" (owner) · parts: "the library: equality and equivalence" (7) to F-280 · defects: R-528, R-1059 (5); R-1016 (14); R-1017 (15) · refreshed.
- F-367 · rewritten in place: "walk: a generic function as a value" (owner) · defects: R-1012, R-1021 (5); R-1018 (8); R-1020 (9) · refreshed.
- F-369 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner) · cut: detail 8 · defects: R-1011 (6); R-1029 (10); R-1031 (11) · refreshed (was split).
- F-372 · rewritten in place: "the code generator: the classes of traits and objects" (owner) · defects: R-1037 (6) · refreshed.
- F-373 · rewritten in place: "the code generator: label and exit" (owner) · defects: R-1042 (9); R-1040 (10); R-1041 (11); R-890 (12); R-322 (13); R-340 (14) · refreshed.
- F-374 · split: keeps "the compiled runtime: the cells of mutable variables and var fields" (owner) · parts: "the compiled runtime: transactions and atomic expressions" (7 with 8) to F-351, copying 12, 13 · defects: R-641 (5); R-322 (7); R-112 (10) · refreshed.
- F-375 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · cut: history 10 · defects: R-1044 (4); R-550 (5); R-697 (6) · refreshed.
- F-377 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner) · defects: R-695, R-991, R-1050, R-1051 (3); R-1070 (8); R-1173 (9) · refreshed (was split).
- F-378 · rewritten in place: "both paths: tuple bindings and tuple parameters" (owner F-369) · defects: R-1054 (7); R-1055 (8); R-1056 (9) · refreshed (was split).
- F-380 · stays as it is: "the checker: numeral defaults and types" (owner F-342) · defects: R-1060 (3); R-353 (8); R-1156 (9) · refreshed (was rewritten).
- F-382 · rewritten in place: "both paths: typecase and its bound names" (owner) · defects: R-1064 (6).
- F-384 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1067 (7) · refreshed (was split).
- F-385 · rewritten in place: "the compiled runtime: the class loader's instances" (owner F-18) · defects: R-1052 (4) · refreshed.
- F-386 · rewritten in place: "the code generator: casts of self and intersection receivers" (owner F-377) · defects: R-1072 (7) · refreshed (was split).
- F-387 · merged into F-363: one subject over both paths with F-363.
- F-388 · stays as it is: "the library: the number types as value objects" (owner F-379) · defects: R-1081 (8); R-1082 (9) · refreshed (was rewritten).
- F-389 · stays as it is: "the code generator: closure class names" (owner) · refreshed (was rewritten).
- F-397 · stays as it is: "both paths: the fold of numerals" (owner F-339) · refreshed (was rewritten).
- F-398 · merged into F-369: walk's twin of F-369's tuple binding; its math-item claim and that claim's mechanism go to F-363 · parts: "both paths: math items after a primary" (1 with 2) to F-363, copying 10-12 · defects: R-1105 (9) · refreshed.
- F-399 · rewritten in place: "the code generator: the classes of traits and objects" (owner F-372) · cut: detail 3 · defects: R-724 (5); R-594 (6) · refreshed.
- F-400 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the checker: inheritance, override and getters" (4 with 6, 7) to F-88 · defects: R-1106 (5); R-1107 (6); R-1108 (7); R-1109 (8) · refreshed.
- F-401 · rewritten in place: "the compiled runtime: transactions and atomic expressions" (owner F-351) · defects: R-1041 (5) · refreshed.
- F-402 · rewritten in place: "both paths: the fold of numerals" (owner F-339) · cut: history 6 · refreshed (was split).
- F-403 · split: keeps "the library: equality and equivalence" (owner F-280) · parts: "walk: dispatch on declared domains" (7 with 8, 9) to F-26, copying 12, 13 · cut: defect 10 · refreshed.
- F-405 · stays as it is: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-1134 (4); R-1133 (6); R-780 (7); R-1139 (8); R-1126 (11); R-744 (12); R-1123 (13) · refreshed (was rewritten).
- F-406 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the checker: self types and intersections" (7) to F-225 · refreshed.
- F-407 · rewritten in place: "both paths: the four numbers of a numeral coercion" (owner) · defects: R-1131 (7); R-1132 (8).
- F-411 · stays as it is: "the library: boolean operators" (owner) · new since 2026-11-24.
- F-414 · split: keeps "the code generator: the classes of traits and objects" (owner F-372) · parts: "the compiled runtime: the cells of mutable variables and var fields" (3) to F-117, copying 4, 5 · new since 2026-11-24.
- F-416 · split: keeps "both paths: an object expression's own members" (owner) · parts: "the checker: declarations that neither path builds" (1 with 2) to F-182, copying 9, 10; "walk: refusals at load of ill-formed declarations" (7) to F-419, copying 9, 10; "the tools: the build and the caches" (8) to F-100, copying 9, 10 · defects: R-26 (2) · new since 2026-11-24.
- F-417 · rewritten in place: "both paths: typecase and its bound names" (owner F-382) · defects: R-1164 (3) · new since 2026-11-24.
- F-419 · stays as it is: "walk: refusals at load of ill-formed declarations" (owner) · new since 2026-11-24.
- F-420 · stays as it is: "both paths: character literals and Char's asExprString" (owner F-329) · defects: R-912, R-931 (4) · new since 2026-11-24.

### The library's arrays and algebra

- F-151 · stays as it is: "the library: the array element bound and algebra" (owner) · refreshed (was split).
- F-152 · stays as it is: "the library: the array element bound and algebra" (owner F-151) · defects: R-292 (3); R-371 (5); R-24 (6) · refreshed (was rewritten).
- F-154 · stays as it is: "the library: array products and shapes" (owner) · refreshed (was rewritten).
- F-155 · rewritten in place: "walk: the load check of a generic beside a plain declaration" (owner F-252) · defects: R-416 (1); no row named (5) · check: beyond its support, a ledger row's status disagrees · refreshed.
- F-156 · rewritten in place: "the library: the array vocabulary" (owner) · defects: no row named (1) · check: cites a thing that is gone · refreshed.
- F-157 · rewritten in place: "the library: array views and slices" (owner) · defects: R-298 (4); R-299 (5) · refreshed.
- F-158 · stays as it is: "the library: fill and tabulate" (owner) · refreshed (was rewritten).
- F-159 · merged into F-229: probes whose present state F-229 holds · cut: detail 3 · refreshed.
- F-229 · rewritten in place: "the library: array factories and the witness typecase" (owner) · cut: property 9 · defects: R-729 (5) · refreshed (was split).
- F-264 · rewritten in place: "the library: array casts" (owner) · cut: history 10 · refreshed (was split).
- F-279 · rewritten in place: "the library: array views and slices" (owner F-157) · cut: detail 2 · defects: R-1161 (7) · refreshed.
- F-284 · stays as it is: "the library: generators and their sizes" (owner F-93) · refreshed (was rewritten).
- F-317 · not about the tree: a provenance of a comment, for `reviews/array-design-ways.md` · refreshed.
- F-361 · merged into F-379: the probe of which F-379 is the landed state · cut: detail 2; history 1, 3-5, 7 · check: cites a thing that is gone · refreshed.
- F-368 · stays as it is: "walk: array literals" (owner) · defects: no row named (5); R-49 (8); R-1025 (9) · refreshed (was rewritten).
- F-379 · split: keeps "the library: the number types as value objects" (owner) · parts: "walk: the load check of a generic beside a plain declaration" (7 with 8) to F-252, copying 12 · defects: R-959 (4); R-550 (7); R-697, R-1044 (8) · refreshed.
- F-421 · split: keeps "the library: integer division and division by zero" (owner F-312) · parts: "the library: order on tuples and comparison values" (1) to F-92, copying 7-9; "both paths: the bare Nothing" (4) to F-21, copying 7, 8 · new since 2026-11-24.

### The specification and the repository's lineage

- F-162 · not about the tree: its rule is in the skill's `references/specification.md`..
- F-163 · stays as it is: "the specification: its two copies and Appendix I" (owner) · refreshed (was not about the tree).
- F-165 · stays as it is: "the repository: lineage and the Java 9 port" (owner) · refreshed (was rewritten).
- F-166 · not about the tree: which text governs is the curator's decision · refreshed.
- F-167 · rewritten in place: "the specification: instantiation exclusion and the examples it refuses" (owner) · defects: R-331 (6); R-406 (8); R-414 (9) · refreshed.
- F-168 · stays as it is: "the specification: the number chapters and integer rules" (owner) · refreshed.
- F-169 · stays as it is: "the specification: the restart's standing and what the draft left unwritten" (owner F-166).
- F-170 · stays as it is: "the library: ranges" (owner F-133) · refreshed (was rewritten).
- F-171 · rewritten in place: "the specification: comprises clauses" (owner) · defects: no row named (6); R-407 (7); R-487 (8); R-489 (9); R-490 (10) · refreshed.
- F-172 · stays as it is: "the specification: the number chapters and integer rules" (owner F-168).
- F-173 · rewritten in place: "the specification: type inference" (owner) · defects: R-442 (7); R-587 (8) · refreshed.
- F-174 · rewritten in place: "the specification: overloading with static parameters" (owner) · defects: R-1048 (9); R-537 (10); R-539 (11); R-779, R-780 (12) · refreshed (was split).
- F-175 · merged into F-171: the same value-level reading as F-171; Appendix I's three departures go with it as bare verdicts · cut: defect 7 · defects: R-487 (5); R-546 (6) · check: a ledger row's status disagrees · check: see its claims file · refreshed.
- F-176 · rewritten in place: "the specification: sizes" (owner) · defects: R-767 (9) · refreshed.
- F-223 · stays as it is: "the specification: overloading with static parameters" (owner F-174) · refreshed (was split).
- F-271 · stays as it is: "the repository: the type group's papers" (owner).
- F-272 · stays as it is: "the specification: coercion resolution" (owner) · refreshed (was rewritten).
- F-273 · rewritten in place: "the specification: type inference" (owner F-173) · defects: R-538 (7); R-496 (8) · refreshed (was split).
- F-300 · not about the tree: `Papers/Variance/README.md` holds the detail..
- F-319 · rewritten in place: "the library: comparisons at NaN" (owner) · defects: R-440 (6) · refreshed (was split).
- F-345 · stays as it is: "the specification: static numerals" (owner) · refreshed (was split).
- F-359 · merged into F-388: the history of the prelude's number types that F-388 states now · refreshed.
- F-371 · rewritten in place: "the specification: omitted types" (owner) · defects: R-405 (5) · refreshed (was split).

### The territory map

- F-179 · stays as it is: "the repository: two runtimes" (owner).
- F-180 · rewritten in place: "walk: import java" (owner) · cut: detail 9; property 6 · defects: no row named (1); R-845 (4) · check: cites a thing that is gone · check: see its claims file · refreshed (was split).
- F-181 · split: keeps "the code generator: where clauses and contracts in a header" (owner) · parts: "the code generator: what it refuses against the one library" (8) to F-34 · cut: property 9 · defects: R-701 (2); R-781 (4); R-774 (5); R-50 (8); R-1173 (11); R-812 (12); R-867 (13) · refreshed.
- F-182 · rewritten in place: "the checker: declarations that neither path builds" (owner) · defects: no row named (1); R-18, R-121, R-122 (2); no row named (3) · refreshed.
- F-183 · rewritten in place: "the compiled runtime: the prelude's vectors" (owner) · defects: R-408 (4); no row named (5) · refreshed.
- F-184 · rewritten in place: "both paths: generic references without static arguments" (owner) · defects: no row named (1); no row named (3) · refreshed.
- F-185 · rewritten in place: "the harness: the two test corpora" (owner) · defects: no row named (4) · check: cites a thing that is gone · refreshed.

## 6. The chunks for the batch mode

Twelve chunks, cut so that every subject's home entries, and every merge, fall in one chunk; the refresh adds each new entry to the chunk of its subject. A subject's chunk is listed in section 3. The entries are in the order of FACTS.

### harness: The harness, the tools, the specification's texts and the repository (29 entries)

Subjects: "the harness: XXX tests and refusals at load"; "the harness: check keys"; "the gate: threads, heaps and JVMs"; "the gate: testSystem's shards"; "the harness: another build's caches"; "the harness: the two test corpora"; "the harness: the team's demos outside the gate"; "the tools: the build and the caches"; "walk: no static checking"; "walk: if conditions"; "the specification: the generated api listings"; "the specification: its two copies and Appendix I"; "the specification: the restart's standing and what the draft left unwritten"; "the specification: omitted types"; "the library: comparisons at NaN"; "the repository: lineage and the Java 9 port"; "the checker: declarations that neither path builds"; "the checker: well-formedness errors".

Entries: F-7, F-17, F-237, F-98, F-99, F-100, F-101, F-102, F-103, F-104, F-105, F-107, F-112, F-113, F-203, F-234, F-283, F-383, F-404, F-239, F-162, F-163, F-165, F-166, F-169, F-319, F-371, F-182, F-185.

### export: The export check, the gate's checker stages and the checker's speed (29 entries)

Subjects: "the checker: the export check and types taken from the api"; "the specification: the export rule"; "the library: the api's members against its components"; "the checker: imports"; "the gate: the values of the checker count and the distance"; "the gate: how the count and distance stages run"; "the checker: speed, memos and memory"; "the checker: errors outside the distance"; "both paths: deterministic order"; "the gate: the method-size guard"; "the checker: choice among a call's declarations".

Entries: F-42, F-43, F-53, F-54, F-63, F-65, F-66, F-231, F-232, F-235, F-236, F-240, F-254, F-266, F-282, F-286, F-287, F-288, F-289, F-290, F-294, F-297, F-334, F-370, F-408, F-108, F-111, F-295, F-354.

### comprises: Comprises, where clauses, self types and exclusion (29 entries)

Subjects: "the checker: comprises clauses and closed traits"; "the specification: comprises clauses"; "walk: comprises clauses"; "the checker: where clauses and conditional extension"; "walk: where clauses and conditional extension"; "the checker: instantiation exclusion"; "the specification: instantiation exclusion and the examples it refuses"; "both paths: the bare Nothing"; "both paths: generic references without static arguments"; "the checker: self types and intersections"; "the code generator: casts of self and intersection receivers"; "the checker: written static arguments against their bounds".

Entries: F-21, F-29, F-44, F-45, F-46, F-47, F-48, F-52, F-62, F-64, F-70, F-72, F-94, F-225, F-227, F-244, F-250, F-251, F-255, F-256, F-121, F-148, F-270, F-377, F-386, F-167, F-171, F-175, F-184.

### classes: The code generator's classes and the shared syntax (30 entries)

Subjects: "the code generator: the classes of traits and objects"; "the checker: inheritance, override and getters"; "the code generator: generic methods on a type-variable receiver"; "the code generator: bytecode verification and local scope"; "the code generator: closure class names"; "the code generator: local functions"; "the code generator: where clauses and contracts in a header"; "both paths: type assumptions"; "both paths: tuple bindings and tuple parameters"; "both paths: math items after a primary"; "walk: array literals"; "both paths: the sum and product signs and operator headers"; "both paths: an api and a component of another name"; "both paths: source spans of comments"; "both paths: operator static parameters"; "both paths: an object expression's own members".

Entries: F-22, F-23, F-39, F-88, F-226, F-233, F-267, F-320, F-325, F-338, F-391, F-392, F-393, F-394, F-409, F-362, F-363, F-369, F-372, F-378, F-387, F-389, F-398, F-399, F-400, F-406, F-414, F-416, F-368, F-181.

### numerals: Numerals: their defaults, folds, constants and places (27 entries)

Subjects: "both paths: the fold of numerals"; "both paths: a numeral at a call"; "both paths: the four numbers of a numeral coercion"; "both paths: string literals and their identity"; "both paths: character literals and Char's asExprString"; "the checker: numeral defaults and types"; "the code generator: numeral constants"; "the library: the numeral types"; "the library: rounding of floats"; "the compiled runtime: component initialization and top-level variables"; "the specification: static numerals"; "walk: a numeral's type at its place"; "walk: choice among declarations by coercion"; "the specification: coercion resolution"; "both paths: a value's printed form and type name"; "both paths: extends Any as Object".

Entries: F-348, F-57, F-74, F-79, F-342, F-118, F-120, F-122, F-123, F-259, F-262, F-304, F-329, F-339, F-340, F-341, F-343, F-347, F-349, F-366, F-380, F-397, F-402, F-407, F-420, F-272, F-345.

### inference: Inference, the expected type and reductions (30 entries)

Subjects: "the checker: static-argument inference"; "the checker: the expected type"; "walk: static-argument inference"; "walk: reduction instantiation"; "the library: reductions, their identities and static arguments"; "walk: a generic function as a value"; "the specification: type inference"; "the repository: the type group's papers"; "the harness: the specification's examples".

Entries: F-28, F-51, F-55, F-56, F-59, F-60, F-73, F-78, F-85, F-87, F-220, F-221, F-242, F-243, F-285, F-344, F-364, F-365, F-114, F-137, F-141, F-143, F-144, F-228, F-248, F-367, F-173, F-271, F-273, F-300.

### overloading: The overloading rules and walk's load check (32 entries)

Subjects: "the checker: the overloading rules"; "the specification: overloading with static parameters"; "walk: dispatch on declared domains"; "walk: the load check of a generic beside a plain declaration"; "walk: two instantiations of one trait"; "walk: the load check of a family's cover"; "the checker: the default bound Any"; "walk: refusals at load of ill-formed declarations".

Entries: F-26, F-27, F-269, F-291, F-49, F-50, F-75, F-76, F-77, F-80, F-245, F-265, F-277, F-281, F-292, F-296, F-142, F-145, F-147, F-252, F-253, F-257, F-258, F-274, F-275, F-318, F-375, F-405, F-419, F-155, F-174, F-223.

### arrays: Arrays, generators, ranges and strings (28 entries)

Subjects: "the library: the array element bound and algebra"; "the library: array factories and the witness typecase"; "the library: fill and tabulate"; "the library: array casts"; "the library: array views and slices"; "the library: array products and shapes"; "the library: the array vocabulary"; "the library: the scalar extension"; "the library: generators and their sizes"; "the library: ranges"; "the library: declarations on the meet, and the Index bound"; "the library: strings and their concatenation"; "the library: order on tuples and comparison values"; "the library: IntMap's union"; "the library: AnyList and List"; "the library: result-only type parameters"; "the repository: authorship of comments".

Entries: F-81, F-82, F-83, F-84, F-89, F-90, F-91, F-92, F-93, F-276, F-278, F-119, F-133, F-230, F-249, F-151, F-152, F-154, F-156, F-157, F-158, F-159, F-229, F-264, F-279, F-284, F-317, F-170.

### natives: Native bindings and their helpers on both paths (30 entries)

Subjects: "the code generator: builtinPrimitive bodies and native wrappers"; "the checker: the types of native helpers"; "walk: loading native helpers and its own operations"; "the library: native bindings and their counts"; "the library: native bindings of the number types"; "the library: I/O streams"; "both paths: exceptions that native helpers raise"; "walk: import java"; "the compiled runtime: the prelude's vectors"; "the library: array stores"; "the repository: CompilerSystem and the compiler's prelude"; "the library: integer division and division by zero".

Entries: F-24, F-301, F-395, F-32, F-293, F-298, F-299, F-303, F-306, F-307, F-308, F-309, F-310, F-311, F-312, F-314, F-321, F-322, F-323, F-327, F-328, F-330, F-332, F-333, F-336, F-337, F-106, F-421, F-180, F-183.

### runtime: The one library compiled, boxing, forks and transactions (30 entries)

Subjects: "the compiled runtime: the one library on the compiled path"; "the compiled runtime: boxing and the cost of loops"; "the compiled runtime: transactions and atomic expressions"; "the compiled runtime: the cells of mutable variables and var fields"; "the code generator: label and exit"; "the code generator: varargs"; "the code generator: forking and the range grain"; "the model program: the Java baseline and the weight reader"; "the model program: under the compiled checker"; "the repository: two runtimes"; "the repository: the steps to the switch-over"; "the gate: step 7, the interpreter's suite compiled"; "the code generator: what it refuses against the one library"; "walk: spawned threads and their exceptions"; "the specification: implicit parallelism".

Entries: F-9, F-11, F-12, F-19, F-302, F-350, F-351, F-355, F-356, F-357, F-358, F-418, F-34, F-58, F-61, F-86, F-335, F-352, F-353, F-381, F-390, F-396, F-410, F-97, F-109, F-117, F-373, F-374, F-401, F-179.

### integers: Integer rules, the flat number types and equality (26 entries)

Subjects: "the library: integer shifts"; "the library: fixed-width overflow"; "the library: integer powers"; "the library: integer conversions"; "the library: integer MIN and MAX"; "the library: wrapping operators"; "the library: GCD, LCM and CHOOSE"; "the specification: the number chapters and integer rules"; "the library: the number types as value objects"; "the library: the flat number types"; "the library: equality and equivalence"; "walk: coercion at its type checks"; "the library: boolean operators".

Entries: F-313, F-124, F-125, F-126, F-128, F-130, F-131, F-132, F-138, F-139, F-261, F-263, F-280, F-305, F-316, F-324, F-326, F-331, F-388, F-403, F-411, F-361, F-379, F-168, F-172, F-359.

### sizes: Sizes, the class loader and template dispatchers (28 entries)

Subjects: "both paths: typecase and its bound names"; "the checker: sizes"; "the code generator: template dispatchers and generic arms"; "the code generator: try, forbid and modifiers"; "the library: dead sizes in FortressLibrary's api"; "the compiled runtime: the class loader's instances"; "the compiled runtime: sizes at run time"; "the specification: sizes"; "walk: sizes".

Entries: F-18, F-20, F-25, F-35, F-36, F-37, F-38, F-40, F-41, F-67, F-68, F-69, F-71, F-268, F-315, F-376, F-129, F-134, F-135, F-136, F-140, F-146, F-222, F-382, F-384, F-385, F-417, F-176.

### Order and the parts that cross chunks

28 parts, 36 claims, leave an entry of one chunk for an entry in another. For each, the writer of the giving chunk cuts the claims and writes a pointer, and the writer of the taking chunk adds them to the taking entry from the old text, with the claims they copy. Apply the taking chunk first, so that no claim is missing between two applies. The order below does that for all but 8 parts (9 claims), marked "against the order"; for those, the claim stays in the history and in `map.json` until its taking chunk is applied, and the record is not read in between.

Order: 1. harness, 2. export, 3. comprises, 4. classes, 5. numerals, 6. inference, 7. overloading, 8. arrays, 9. natives, 10. runtime, 11. integers, 12. sizes.

- To harness from runtime: F-9 (6, 7), "walk: no static checking", to F-7.
- To harness from classes: F-416 (1, 2, copying 9, 10), "the checker: declarations that neither path builds", to F-182.
- To harness from classes: F-416 (8, copying 9, 10), "the tools: the build and the caches", to F-100.
- To export from inference: F-73 (3), "the checker: choice among a call's declarations", to F-408.
- To export from comprises: F-94 (3), "the checker: speed, memos and memory", to F-65.
- To export from overloading: F-281 (4), "the checker: the export check and types taken from the api", to F-282.
- To export from inference: F-365 (7), "the checker: speed, memos and memory", to F-65.
- To export from runtime: F-396 (14), "the checker: choice among a call's declarations", to F-408.
- To comprises from overloading: F-76 (6), "the code generator: casts of self and intersection receivers", to F-377.
- To comprises from overloading: F-76 (7), "the checker: comprises clauses and closed traits", to F-72.
- To comprises from overloading: F-281 (8), "the checker: where clauses and conditional extension", to F-250.
- To comprises from classes: F-406 (7), "the checker: self types and intersections", to F-225.
- To comprises from natives: F-421 (4, copying 7, 8), "both paths: the bare Nothing", to F-21.
- To classes from runtime: F-352 (8), "the code generator: the classes of traits and objects", to F-372.
- To numerals from inference: F-73 (5), "the checker: numeral defaults and types", to F-342.
- To numerals from natives: F-328 (3, 4), "both paths: a value's printed form and type name", to F-123.
- To inference from integers: F-131 (9, 10), "walk: reduction instantiation", to F-228.
- To overloading from integers: F-403 (7-9, copying 12, 13), "walk: dispatch on declared domains", to F-26.
- To overloading from classes: F-416 (7, copying 9, 10), "walk: refusals at load of ill-formed declarations", to F-419. Against the order.
- To overloading from integers: F-379 (7, 8, copying 12), "walk: the load check of a generic beside a plain declaration", to F-252.
- To arrays from natives: F-421 (1, copying 7-9), "the library: order on tuples and comparison values", to F-92.
- To runtime from natives: F-301 (6, 7, copying 8), "the compiled runtime: boxing and the cost of loops", to F-11. Against the order.
- To runtime from natives: F-333 (4), "the compiled runtime: transactions and atomic expressions", to F-351. Against the order.
- To runtime from classes: F-414 (3, copying 4, 5), "the compiled runtime: the cells of mutable variables and var fields", to F-117. Against the order.
- To runtime from classes: F-181 (8), "the code generator: what it refuses against the one library", to F-34. Against the order.
- To integers from arrays: F-90 (8, copying 10), "the library: the flat number types", to F-131. Against the order.
- To integers from numerals: F-366 (7), "the library: equality and equivalence", to F-280. Against the order.
- To sizes from numerals: F-342 (6, copying 10, 11), "the checker: sizes", to F-67. Against the order.

## 7. The pilot

The curator reads the pilot before any chunk runs. Its first round is a mix: one case of each kind, so that he sees what the method does to each. Each case names the entries that its writer needs. Where it could, a case uses entries that the new scenarios of the test of decisions rest on (`explorations/coordinator/process-engineering/record-test/2026-11-24/README.md`), so that the test can check the pilot. That list holds no entry that the checks of 2026-11-24 found false, so case 4 uses F-63, which the curator asked about. The refresh keeps the seven cases and their entries; where the base or the rules changed a case, the case says what it now does.

### The first round

1. **An entry with several subjects, split: F-374** (scenario 3). It keeps its subject, "the cells of mutable variables and var fields", which it owns. Its part on the atomic expression, claim 7, goes to F-351, the owner of "transactions and atomic expressions", with claim 8, now a pointer to F-380 (R-1043 is fixed), and a copy of its tests and report section (12, 13). Claim 4, "so an `atomic` block tracks a `var` field", lost its fixed row at the base and stays, as what the cell means. Claim 11, the one `value` object with a `var` field (`Lazy`), stays as where claim 10 bites; on 2026-11-24 it went to the report, which the rules no longer allow. The descriptions of claims 5 and 10 go to R-641 and R-112; their verdicts stay. Entries: F-374, F-351.
2. **Two entries that say the same, merged: F-143 into F-141** (scenarios 5 and 6). F-141 says that under walk a type parameter that nothing at a call fixes takes its declared bound; F-143 is that rule's exception, an F-bounded parameter that stays open. One entry holds the rule with its exception. The claims of both on reductions (F-141's 6 and 7, F-143's 2 and 3) go to F-228, the owner of "walk: reduction instantiation", which already states them. The descriptions of the defects go to R-587, R-589, R-591, R-612, R-616, R-663, R-716 and R-825. Neither entry changed. Step 2 cut F-141's claim 14 (it waits for the curator's decision) and kept F-143's claim 5 (evidence); step 4 confirmed that the four claims on reductions move. Entries: F-141, F-143, F-228.
3. **A defect beside its property: F-279** (scenario 9). At the base R-808 is fixed: claims 3 and 4 are now properties, that a slice of a shifted `Array2` and the `shift` of a slice read the right elements. The defect beside them is claim 7: compiled under the one library, a column or row subscript of a shifted `Array2` is refused (R-1161), whose cause goes to the row. Claim 1 stays; claim 2, line numbers alone, is cut. It stays beside F-157, the owner of "array views and slices". Entries: F-279, F-157; R-1161.
4. **An entry that the checks of 2026-11-24 found false or stale: F-63.** The checks find two claims false today (the reason given for the abstract `split` pair, and "no test gates that edit"), two citations gone (the report's `QQ` clause, the moved `Condition` line), and the ground of the `Condition.map` error unsettled (`../postmortem-2026-11-24-record-regrowth/evidence/stale-claims.md`, F-63). Under the rules it is rewritten in place and loses no claim: claim 8 says what closing `QQ` by `...` means, so it stays with claim 4 rather than going to F-64; claims 5 and 7 are the measured and the inferred evidence of claims 1 to 3, so they stay rather than going to the history. The false reason and the stale citations are corrected, and the unsettled ground is settled before any new wording. The map of 2026-11-24 gave this case as a split; the refresh does not. Entries: F-63, F-286, F-297, F-64.
5. **An entry that is mostly history: F-240** (scenario 4). It is a time log of the gate. At the base its opening gives the times at climb batch 37b's gate, 110 s and 199 s (claim 1): that is the entry's present value, a measurement bounded to its day, and it stays; on 2026-11-24 it was "out" as detail. The times at earlier batches and the cost of checking every operator (claims 2 to 5) are cut. Its two lasting properties stay: the count table records no seconds, so the times are the log's file times (6), and load can lengthen a stage more than twofold, so times compare only under like load (7). Claim 8 keeps only the sources of what stays. Its subject's owner is F-111, how the count and distance stages run. Entries: F-240, F-111, and F-43 for the scenario.
6. **A sound entry with one subject: F-179** (scenario 3). It owns "the repository: two runtimes", the checks find nothing, and it stays as it is. Entries: F-179.
7. **One whole subject, as it would stand: "the harness: XXX tests and refusals at load"** (scenario 12). Four entries have it as their home, and F-108's claim 4 speaks to it. After the sorting it stands as four entries. F-102, the owner, holds the interpreter corpus's `XXX` rule, with F-383's `load_` key in place of its pointer to F-29, which the checks find beyond its support. F-103 holds the compiled corpora's `XXX` rule. F-383 changed at the base: it holds what walk's harness counts as a refusal at load (R-1160 for the parser's syntax check), and now also how a refusal and a library failure are asserted; it stays as it is, and keeps its claim 3, the compiled corpora's naming, which its claim 4 rests on (the map of 2026-11-24 sent claim 3 to F-103 in this case but kept F-383 whole in section 5). F-108's claim 4, which the map of 2026-11-24 sent to F-102, stays in F-108: step 4 found it says what F-108's varying order means for the gate. F-104 holds a thrown `CompilerError`'s path through the harness; its claim 1, the three streams, goes to F-98 (check keys), and its claim 2, that `Shell` does not catch the error, stays as the reason it reaches the harness. Entries: F-102, F-103, F-104, F-383, F-108, F-98, F-34.

The refresh adds no case for the rules of 2026-12-01 on their own. Three entries of step 1 show them at small scale, and a pilot may add one: F-35, whose claim 4 states the checker's rule only as it applies to its nine declarations and so stays (a sentence that does two jobs goes with the claim it serves); F-416, whose four claims share only the rung that made them and go to four entries, each with its own test; and F-163, which the map of 2026-11-24 called not about the tree.

### The second round

The second round is one whole chunk: **inference**, "Inference, the expected type and reductions" (30 entries). After the refresh it holds four splits, seven merges (F-51 and F-55 into F-73, F-56 into F-87, F-143 into F-141, F-220 into F-285, F-243 and F-248 into F-242), fifteen entries rewritten in place, three that stay, sixteen entries with a defect beside a property, six with a finding of the checks of 2026-11-24, two that are mostly history, one not about the tree (F-300), and whole subjects of four or more entries ("the library: reductions" with eight, "walk: static-argument inference" and "the checker: the expected type" with five). It holds eight kinds of case, as many as any chunk (export and arrays tie with it), and the most merges. Four of its entries were read again in step 1 (F-85, F-114, F-285, F-367), so it also shows the refresh's judgements. It holds the entries of scenarios 5 and 6 (F-141, F-143, F-228, F-221), so the test of decisions checks it.

## 8. What could not be settled

Joined from the last list of each claims file of 2026-11-24, each point once, then what the refresh raised. Where the base or the refresh settled a point, the point says so. The file is named after each point; where two files raised it, both are named. A writer settles the point of an entry before he rewords it, and does not delete the claim meanwhile.

### Claims that no check read against the tree

- Every behavioural claim of the chunks `landed-3` and `spec`: no source read it against the tree, so "sound as checked" means only that the cited items exist (landed-3, spec). The harness pilot ran no claim that needs a build or a test either (harness).

### Claims that today's checks left open

- F-19, "walk makes each block a task", and F-348's clauses on top-level initializers and unnamed imports: not checked again, and no other entry holds them (exec).
- F-20 and F-40, "no optimization uses a size": rests on a code reading of 2026-09-24 (exec, checker-1).
- F-11, "no such kernel compiles yet": not checked against F-352, F-358 and F-396, which run a compiled `Array1` loop against the one library (exec).
- F-27's `GenericBesidePlain*.fss` tests: found only under `compiler_tests/`; which walk tests the entry means is not known (exec).
- F-114's five examples that pass by walk's open parameter may now pass by F-228's join; P-124 against the five `library/` examples that run in no suite (harness).
- F-39: whether nine test files declare an `opr` parameter (15 by a loose grep, 2 by a strict one) (checker-1).
- F-43 against F-80: whether the overloading memo keeps every input (F-80) or keeps a verdict per pair across traits and hides errors (F-43) (checker-1, checker-2). Settled at the base: F-43 now says that the memo reuses a verdict only between contexts of one key (R-562 is fixed), and F-80 points to it.
- F-54: whether its pointer to F-233 is unsupported, as the one in F-53 is (checker-1).
- F-57: whether `x + 1` under `T extends Integral[\T\]` still fails the checker on today's library (checker-1).
- F-58: whether the 42 sites still hold (checker-1).
- F-63: the ground of the `Condition.map` error, what its history sentences refer to, and its overlap with F-286, F-297 and R-355 and R-357 (checker-2).
- F-74: whether its content now belongs to F-341 (this map merges it); its R-962 is CONTESTED, which it does not say (checker-2).
- F-77: whether its words about R-555 were wrong; the scout and the writer disagree (checker-2).
- F-66, F-67, F-75, F-90: status words were cut and a `#stopped` rule was made true, but which entry held which word is not given (checker-2).
- F-84: its citation `research/extracts/ParkPOPL2019.txt:437-438` was not checked (checker-2).
- F-93 and F-237: whether their designs are a worker's choice or the coordinator's; the list of stale claims says so, the entries do not (checker-3).
- F-94 and F-227: with `Number` no longer closed, whether any library call still meets the closed-trait case (checker-3).
- F-254: what `FortressLibrary.fss:131` should hold for the claim (checker-3).
- F-265: whether walk still stops with an `InterpreterBug` at an `Object`-bounded type variable given a tuple; its probe is gone (checker-3).
- F-267: whether the checker still refuses the subtrait; there is no row, no test, and the probes are gone (checker-3).
- F-225, claim 14: the Papers line, `CompilerAlgebra.fsi` and commit `655e65d53` were not checked; F-377 and F-385, which claims 11 and 12 rest on, were not read (checker-3).
- F-240: the times 65 s and 117 s are not in a file that the scout read (checker-3). At the base they are 110 s and 199 s at climb batch 37b's gate, sourced to the gate's log and `climb-batch-37b/gate/distance.txt`; not read against those files.
- F-290 and F-292: their counts (624, 92, 25; 86, 263, 1,318) are of one tree each and were not measured again (checker-4).
- F-308: the counts 30, 30, 40, 93 and 100, and its 30 against F-299's 31 for `NN64`, were not counted again (checker-4).
- F-299: its count, 373 of 401, is false today (372 and 402); which bindings moved was not traced (checker-4). The base still says 373 of 401; the refresh sends the count to F-32, whose writer counts again.
- F-298: `NamingCzarJUTest.testForeignOneLibrary` was not searched (checker-4).
- F-309: no test; its design rule rests on one probe with a prototype (checker-4).
- F-315, claim 5, and F-320, claim 5: a `test` method compiled once in a probe, and F-34's measure on `dbf4825e0`, were not run again (checker-4).
- F-314, claim 4: the subject of R-75 could not be told apart by a search for its number (checker-4). Settled: R-75 is `nanoTime`'s type on the two paths, open.
- F-352 and F-353: their history and their present halves could not be told apart where the entry gives no date (checker-5). The refresh judged F-353 claim by claim (step 1) and F-352's history claims (step 2); both stay merged into F-381.
- F-390 cites "the six `OneLibraryVarargs*.test`"; the scout found 7 files (checker-5).
- F-336, claim 3, against the pilot's finding on F-396 (R-1103 "against either library"): the finding names F-396 only, so whether F-336's scope is wrong is open (checker-5). Settled at the base: R-1103 is fixed, and F-336's claim 3 gives the field `ONLY` under either library.
- F-337's `mustUseSystemLoader`, F-365's `instantiatedReference`, F-391's `hasBodyInItsTrait` and F-393's rehearsal patch were not checked by the scout (checker-5).
- F-117, claim 2: an arrow-typed mutable variable runs, but no test runs one (landed-1).
- F-129, claim 5, against F-140, claim 9: R-962 is plain fact in one and contested in the other (landed-1).
- F-138, claim 5: R-442's text does not hold the claim; F-173 cites the same row (landed-1).
- F-144, claim 3: R-665 holds another claim, and no other row was found for a reduction that stops at its first join (landed-1).
- F-148: no other entry gives walk's rule for an `extends` list, so whether the checker reads it the same is open (landed-1).
- F-230, claims 4 and 5: a key repeated with the same value throws, where the specification names only a different value; whether this is a departure is open (landed-2).
- F-248, claim 3: whether R-21 still stops a `SUM` of `SUM`s, given F-253's inference (landed-2).
- F-252, claims 12 and 14: beyond their support by the pilot, though the scout found the tests (landed-2).
- F-259, claims 1 and 2: no other entry and no skill sentence holds them, and the cited section of `revival-changes.md` is missing (landed-2).
- F-262, claim 1, and F-263, claim 6: known by reading or by the distance stage only (landed-2).
- F-366, claim 3: whether the curator's words of 2026-11-16 ("Good. Makes sense.") make the subtyping order a decision (landed-3).
- F-165, claim 4: that the `FTypeArrayList` fix is the only piece of the port that still runs was not checked in the tree (spec).
- F-359, claims 1 and 2: the dated claims and the `git log -S` command were not run again (spec).
- F-345, claim 8: the specification's build and its warning count were not run (spec).
- F-176, claim 9: the cited range `IntNat.java:126-147` against the method's lines, `:127` to about `:146` (spec).
- F-272, claim 6, and F-319, claim 9: no `.test` file was found beside the named walk tests; whether the harness needs one is open (spec).

### Entries and the skill that may disagree

- F-180, claim 6, says that a helper raises by naming a prelude class; F-336 says that the raise names its exception by simple name through `LibraryNames` (arrays). The refresh cuts F-180's claim 6; F-336 holds the subject.
- F-183, claim 1, says that the compiled path's only array-like types are the prelude's two; under the one library's selection (F-381, F-396) the one library's arrays compile (arrays).
- F-324, claim 3, against the skill: `revival-changes.md:112` gives `x.asRR64` as each type's getter, while F-324 and F-323 say that no type declares it (landed-2). Settled at the base: each number type declares the getter `asRR64` (F-324, claim 9; F-311; F-323).
- F-373, claim 10, says that walk's `catch` of `Exception` takes an exit (R-1040); the skill (`compiler.md:151`) says that a `catch` of the library's `LabelException` takes it (landed-3).
- F-385, claim 4: the skill (`revival-changes.md:41`) says no test covers the generic object of R-1052, while R-1052 is FIXED (landed-3).
- F-382 (R-1064), F-388 (R-1081), F-373 (R-1041, R-1042), F-401 (R-1041) and F-76 (R-547) name CONTESTED rows without saying so, as F-175 does; whether each should say "contested" is open (landed-3, spec). At the base R-547 is FIXED, and F-175 is corrected tonight apart from this map.

### Claims that may be choices, or rules of work

- F-112, claim 3, the rule that a rung updates a citation that it moves: no source says whether the curator decided it, so its kind, choice, is open (harness).
- F-97's microGPT sentence: whether it belongs here, beside F-58, or in an entry on the model program (harness). Its claims file counts it as history; the refresh keeps it, as a condition of step 7's list (it holds none of microGPT's components).

### Defects and gaps that only the entry holds

- These name no ledger row: F-17 (an empty cache), F-28, claim 3 (11 of 18 type classes without a case), F-35, claim 6 (the export checker and dead sizes), F-43 (the memo's hidden errors), F-98, claim 3 (a misspelt key), F-118, claim 3 (which numerals reach the fallback), F-121, claims 4 and 5, F-155, claim 5 (one family across two imported apis), F-255, claim 7, F-256, claim 3, F-295, claim 4, F-321, claim 2, F-322, claim 3, F-343, claims 4 and 5 (`'a' || 'b'`), F-409, claim 6 (exec, checker-1, checker-3, checker-4, checker-5, landed-1, landed-2, harness, arrays). The map sends each to a new row (section 5, "no row named").
- These name rows that no other entry names: F-152, claims 3 to 6; F-157, claims 4 and 5; F-181, claims 2, 6, 8 and 13; F-182; F-184, claims 1 to 3; F-279, claims 3 and 4; F-325, claims 6 to 8; F-335, claim 6; F-364, claims 6 to 8; F-365, claims 9 and 10; F-368, claims 6 to 9; F-376, claim 3; F-390, claims 5 and 6; F-392, claim 3; F-394, claims 5 and 7; F-396, claims 9, 12 and 13 (arrays, checker-5). The files left to this map whether the ledger alone should hold them; the map sends each description to its row and leaves the row's number in the entry.
- F-151, claim 5: a plan, "no run measures what keeps a scalar `T` apart from `String`", that no other entry holds (arrays). The refresh keeps it, as the limit of claim 4's evidence.
- F-159, claim 7: walk's present load check has not been run on the pair, and no later entry settles it (arrays). F-185, claim 5 (121 files) was not counted again (arrays).

### Raised by the refresh

- F-418 against R-82: the row's claim (a thread handle with no methods) disagrees with its own notes and with F-418 and F-335 (`Thread`'s methods raise `FailCalled`), as found on 2026-11-30.
- F-321: R-895, a `systemOps` binding that stops its component, is FIXED by moving `System`'s strings to `stringOps`; the checker's reading of the whole helper class, which the entry states, has no open row. Whether that reading is the team's design or a defect is open.
- F-343, claim 4 (`'a' || 'b'`), and F-363, claim 9 (a selector after a superscript): no row, and a worker chose to leave the first. A writer checks the specification and the team's design before either is called a defect.
- F-181, claim 8: an array comprehension has no case in the code generator; R-50 holds array comprehensions under walk. Whether R-50 covers the compiled path is open; the refresh sends the claim to F-34.
- F-411, claim 5: the specification's trait `Boolean` gives `NOR` a typeset sentence that describes `OR`, beside the property `(a NOR b) = NOT (a OR b)` that the library follows. No row holds it (a search of the ledger for "typeset" and `NOR` finds none).
- F-416, claims 1 and 2: whether a `dim` declaration belongs with F-182's declarations that neither path builds; walk accepts one without its `default` clause, and the compiled checker refuses any (R-26).
- F-421, claim 4 (`Maybe`'s getter `isNothing`): no subject of its own; the refresh sends it to F-21, the entry of `Maybe`'s `Nothing`.
- F-316, claim 9, named review-queue item 333 (what `ZZ`'s `CHOOSE` answers at a negative `n`); an entry holds no review-queue item, so the refresh cuts it, and the queue keeps the question.
- F-131, claim 7: "`NN32` does not yet convert into `RR64`, and P-75 decides that it will" is a gap that names no row.
- F-35, claim 6: the export checker reports an api declaration missing where a component leaves out its dead size; no row holds it.
- The chunk "overloading" holds 32 entries with F-419, the most that a chunk may hold.

