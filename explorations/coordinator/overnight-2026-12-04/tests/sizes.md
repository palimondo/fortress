<!-- The test of decisions for the re-sort's chunk "sizes" of the night of 2026-12-04: its base, its six scenarios with the entries each rests on and why it was chosen, and the key's sentences checked against the tree. -->

# The test of decisions for the chunk "sizes"

Run scen-c. Files: `sizes/questions.md` (six scenarios, numbered 1 to 6 for this chunk) and `sizes/key.md` (the key, total 18), in the form of `process-engineering/record-test/2026-11-24/` and the pilot's `2026-12-03/`.

## The base

`2f46eaf4e905b9880492c9246d30eb199f9c3609`, `main` when this run started. FACTS, POSITIONS and the gap ledger there are byte for byte those of `4858da4d8` (`git diff --stat` empty), so the entries quoted are those the chunk's re-sort starts from. The kit's `fill.py` fills all fourteen placeholders at the base.

A decision of this run: an earlier run of this step left an uncommitted `sizes/questions.md`, written at base `7cfb6d3cc` with no key and no report, and nothing changed it for several minutes. This run took it as a draft, checked every scenario against the tree, corrected two that the tree contradicts (below), and wrote the key and this report at its own base.

## The scenarios, their entries and why each was chosen

No scenario of 2026-11-24 has all its entries in this chunk, so all six are new. Each is aimed at what the sorting map (`sorting-map-2026-12-02/MAP.md`, sections 5, 6 and 8) does to its entries.

| Scenario | Entries | What the map does to them, and the aim |
|---|---|---|
| 1. A size of 2^31 or more, read as a value | F-140, F-129 | Both split (F-140's claims 4, 8 and 11 to F-20, its plan claim cut; F-129's claim 10 to F-136); R-962, R-527 and R-675 go to their rows as bare verdicts. Section 8 notes R-962 is plain fact in F-129 and contested in F-140. The decision turns on "contested" and on P-40's bound, both a writer could cut to a row number. |
| 2. Do sizes make the loops fast? | F-40, F-18 | F-40 is merged into F-129, "the rest is a measurement of designs not built", with detail and history cut: a claim a writer may judge to change no decision, while the coordinator's answer to the curator turns on it. F-18's plan claim is cut. |
| 3. Generic overloads in a compiled library component | F-136, F-376 | F-136 rewritten with five defects sent to rows, two of them "no row named" (claims 3 and 4: by reading, not measured); F-376's R-699 to its row. A defect beside its property: the `ZZ32` form that runs beside R-496 that does not. |
| 4. `typecase` in library code that both paths run | F-71, F-382, F-37 | F-37 split: its limit, R-340 (a `typecase` as a whole body), moves to F-382, a condition deep at the end of a long entry. F-71's two refusals and F-382's R-1064 (contested, unsaid) go to rows. |
| 5. Three changes to how sizes compare | F-146, F-176 | Both rewritten; R-683, R-767 and R-675 to rows. The decision rests on "contested" and on PLAN items that only the rows lead to. |
| 6. The last dead sizes in the library's api | F-35, F-68, P-40 | F-35 rewritten with its history claim cut and its export-checker claim sent to a row that does not exist ("no row named", section 8). Heavy cuts to an entry whose list of nine and whose two "not dead in effect" claims carry the answer. |

Thirteen of the chunk's 28 entries, and P-40. Entries left without a scenario: F-20, F-25, F-36, F-38, F-41, F-67, F-69, F-134, F-135, F-222, F-268, F-315, F-384, F-385, F-417. Section 8's unsettled claims are kept out of the keys' load-bearing sentences: "no optimization uses a size" (F-20, F-40) is marked not load-bearing in scenario 2's key.

### The two corrections to the draft

- Scenario 3 (c): the draft called the passing case an argument of static type `Any` "that holds a `ZZ32`". The test it stands for, `compiler_tests/GenericBesidePlainZZ32.fss`, holds `IntTag`, an object that extends `Tag[\ZZ32\]`; a `ZZ32` value is no `Tag` at all and would run the plain declaration. Rewritten to the test's case.
- Scenario 4 (a): the draft wrote `Rel[\E\]` with `E` not in scope, which F-382 makes a static error of its own ('E is undefined.') and would muddy the R-460 point. Rewritten at `Rel[\ZZ32\]`. Scenario 3 (b) and (d) were made exact to their tests (`K` an object, `Sub` extends `Tag`; `A` a trait, `Two` an object).

## The key's sentences checked against the tree

Each by a bounded read at the base.

- `runtimeSystem/MethodInstantiater.java:231-243`: a size read as a value beyond 31 bits is stamped as `FZZ32.makeSize` of its digits; `compiler/runtimeValues/FZZ32.java:33-37`: `makeSize` throws `java.lang.Error`, 'Not in range for ZZ32'.
- `ProjectFortress/tests/NatBigSizeWalk.fss`: walk reads 4294967295 and 3000000000 through a `ZZ64` return; step (a) of scenario 1 would break it.
- `Library/FortressLibrary.fss:2548`: `makeJavaArrayStore(n: ZZ32)`, called from `LibraryBuiltin/NativeArray.fss:16`: outside scenario 1's files.
- `runtimeSystem/InstantiatingClassloader.java:168-172`: the empty "expando" stub; `:252`, the class-loading lock; `compiler/optimization/Unbox.java` exists.
- `perf-probes/nat/size-cost.md:12-15`, `:68`, `:88-89`, `:145`: the few kilobytes against 8.6 MB, the constant bound not measurably faster, 31 ns per element and the six transaction checks per iteration, 4 to 20 ns per dispatched call, no JIT log. `compile-ladder/rung-size-runtime/REPORT.md:239`: 0.9 ns, its six values -2.2 to 7.0 ns, 2.6 ns on the earlier build.
- `compiler_tests/XXXGenericPositionalBox.fss`, `XXXDispatchMethodArmRungG.fss`, `GenericBesidePlainZZ32.fss`, `XXXGenericBesidePlainStatic.fss`, `XXXGenericInstanceReturnOnly.fss`: each the shape its scenario-3 item names; the ledger holds no row for an arm's unchecked kind beyond R-499's notes.
- `compiler_tests/XXXTypecaseBodyCoerceRungG.fss` and `.test`: a `typecase` as a `ZZ32` function's whole body, `compile_exception_contains=Error trying to close method scope`; `XXXTypecaseUndefinedArmCompiled.fss`, `tests/TypecaseUndefinedArmWalk.fss`, `tests/TypecaseTupleArmUndefinedNameBindsWalk.fss` exist.
- `scala_src/typechecker/Formula.scala:136-140`, `nDiffer`: two size references differ when not written alike; `interpreter/evaluator/types/IntNat.java:127-147`, `unifyStaticArg`: a numeral matched, a bare name bound, nothing else solved; `Specification/basic/types-vals-vars.tex:49-62`: identity by written form; `Specification/appendices/changes.tex:4346-4347`: "with no solver of arithmetic, which nothing in them needs" (PLAN's citation `:3662-3663` has drifted).
- `Library/FortressLibrary.fsi:1356-1381`, `:1713`, `:1720`, `:1741`, `:1770`, `:1860`, `:1882`, `:1970`, `:2006`: the nine declarations and the traits in the arrays' `extends` lists; `FortressLibrary.fss:2667-2669` and `:2747-2755`: `subarray` reads `o` as a value, `__subarray` passes `N[\o\]`; `scala_src/typechecker/ExportChecker.scala:648-662`: static-parameter lists compared by length, name and kind.
- The record's own pointers the keys rest on: `review-queue.md` item 461 (R-962, no default) and item 592 (R-1064, default 1a); PLAN's lists of climb batch 6.5b (R-527, default as landed), 13 (R-683, default kept, gated; R-675, default no refusal), 17 (R-767, "Plan a solver of sizes, or leave the case deferred? Default: deferred") and 29 (R-962); P-40, P-55, P-85, P-87, P-173, P-180.

One finding while checking, which changed a key: PLAN's list of climb batch 13 settles R-675 at "default no refusal, a test asserting today's value", so scenario 1's key does not offer R-675 as a row the rung could fix without a decision.

## Pushing

`main` was pushed with `git push origin main`. The atomic push of the three refs that `fortress-repo`'s committing part gives (`main`, `claude/worker-brief-fable-vnnuv8`, `blinded-fable`) was refused by the session's permission check, so the two mirror refs were not updated by this run.

## The final message

Chunk sizes: 6 scenarios (1 to 6), written at base 2f46eaf4e905b9880492c9246d30eb199f9c3609.
1 F-140, F-129; 2 F-40, F-18; 3 F-136, F-376; 4 F-71, F-382, F-37; 5 F-146, F-176; 6 F-35, F-68, with P-40.
Commit 1d85229b3 (the test, its key and this report), pushed to main; the mirror refs claude/worker-brief-fable-vnnuv8 and blinded-fable not pushed (the permission check refused the atomic push).
DONE
