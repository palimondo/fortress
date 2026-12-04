<!-- The report of the test of decisions for the re-sort's chunk "natives", night of 2026-12-04 (run scen-c): its base, its six scenarios with their entries and why each was chosen, the key's sentences read against the tree, and its final message. -->

# The test of decisions for the chunk "natives"

Run `scen-c`, brief `briefs/S01-scenarios.md`. Files: `tests/natives/questions.md` and `tests/natives/key.md`, in the form of `process-engineering/record-test/2026-11-24/` and of the pilot's `2026-12-03/`.

## The base

`4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when the work started. FACTS, POSITIONS and the gap ledger were read as they stood there; at the commit of this test they are unchanged (`git diff --stat 4858da4d8 main --` of the three files is empty). Nothing under `overnight-2026-12-04/runs/` was opened.

## The scenarios

None of the 26 entries of the test of 2026-11-24 lies in this chunk, so no scenario is taken from it; all six are new. The total is 18 (decision 0-2, sources 0-1, each).

| Scenario | Entries quoted | What the sorting map does to them (MAP.md, sections 5 and 6) | Why chosen |
|---|---|---|---|
| 1. A new `System` native, and two stages that read 0 | F-321, F-322, F-299 | F-321 split (claim 5 to F-293), a defect with no row (claim 2); F-322 rewritten, a defect with no row; F-299 split (its count to F-32), detail 9 cut, R-551, R-846, R-864 to bare verdicts | Turns on F-321's evidence sentence "neither stage of the gate reads `System`" (claim 6, detail), which a writer could judge to change no decision; and on F-299's string pattern, inside the detail that the map cuts (claim 9) |
| 2. A helper that raises | F-24, F-336 | both stay; F-180's claim 6 on the same subject is cut, F-336 owning it | The mechanism of a helper's raise on both paths, and the condition deep in F-24 that any other Java exception escapes every `catch`; the message dropped under both libraries and walk (F-336, claims 3 and 5) |
| 3. A new binding over `NN32` | F-308, F-298 | F-308 split (claims 2, 5, 7 to F-323, claim 6 to F-312), R-885 and R-886 to bare verdicts; F-298 rewritten, R-849, R-865, R-884, R-882, R-883 to verdicts | The identity transfers (F-308 claim 4, stays) and "only the guards check" (claim 5, moves to F-323): a requirement split from its condition; and R-885's verdict sent to the row |
| 4. Buffering the writers | F-330, F-332 | F-330 merged into F-332, detail 8 cut | F-330's claim 6, a worker's choice and its reason (`atomic` around I/O), and F-332's judge's choice: claims a writer could cut as history while the curator's question turns on them |
| 5. The natives as written `import java`, for speed | F-301, F-180, F-298 | F-301 split (claims 6, 7 to F-11, against the order, copying 8), history 4 cut; F-180 rewritten, claims 6 and 9 cut, R-845 to its verdict | F-301's limit (observed once, under the trait form, no timing), a condition at the end of a long entry that also travels to F-11; F-180's walk gaps |
| 6. A helper over the run time's state | F-337, F-106 | both stay; F-106 keeps R-368 as its verdict | F-337's "what it means" sentence and F-106's skip rule (package methods are wrapped), conditions that a reader needs whole; the section-8 point on F-337's `mustUseSystemLoader` was settled by reading it |

That is 13 of the chunk's 30 entries, and through the moves four more (F-11, F-32, F-293, F-323). The rows behind the scenarios: R-845, R-885, R-368, R-846, R-864; the review-queue items 383 and 412; P-58 and P-33.

### Copy q's placeholders, if the chunk applies its plan

By the map's dispositions: scenario 3 adds `{FACTS 323}` after `{FACTS 308}`; scenario 4 drops `{FACTS 330}` (merged into F-332); scenario 5 adds `{FACTS 11}` after `{FACTS 301}`, but the move of F-301's claims 6 and 7 to F-11 runs against the order (MAP.md, section 6), so until the runtime chunk is applied those claims stay in F-301's history and `map.json`, and the scenario keeps `{FACTS 301}` alone. Check each against the chunk's applied plan: a held change keeps the old number.

### Claims kept out of the key (MAP.md, section 8)

- F-299's and F-308's counts (373 of 401, false today; 30 against 31): no key turns on a count.
- F-183's claim 1 (the only array-like types), F-309 (no test, one probe): no scenario.
- F-180's claim 6 (a helper raises by naming a prelude class), which the map cuts as stale: scenario 5's key uses only claim 7 (walk's end of run through a written `import java`), and scenario 2's uses F-336.
- F-321's reading of the whole class, whose status as design or defect is open: the key calls it a property and files no row on it.

## The key's sentences read against the tree

Each at the base, by a bounded read:

- `Library/System.fss:39-53`: `getEnvironment` and `getProperty` over `FlatString` on `stringOps`, with `String` overloads that flatten in a `typecase`.
- `nativeHelpers/systemOps.java:24`: `getArgs` answers `FStringVector`; `compiler/NamingCzar.java:340-341` maps it to `StringVector`; `:490` maps a Java `String` to the one library's `String`.
- `coordinator/tools/distance/run.sh:87-90`: the fourteen components, no `System`; `checker-count/run.sh:75`: `TARGET=Library/FortressLibrary.fss`.
- `interpreter/glue/StaticNativeApp.java:60-82`: the carriers, `NN32` in `int`, and no Java type for a parameter declared `String`; `:260-282`: a raise named `fortress.<Api>$<Name>` becomes the library's object, any other `RuntimeException` is rethrown.
- `compiler/runtimeValues/Utility.java:36-72`: the class by `LibraryNames`; the field `ONLY` for an object without a constructor over `String`; `Library/FortressLibrary.fsi:1263`: `object IntegerOverflow extends UncheckedException`.
- `nativeHelpers/simpleIntArith.java:64`, `:79-80`, and `simpleArbitraryPrecisionArith.java:149`: raises by `makeFortressException` with a simple name.
- `compiler/BuiltinPrimitiveRewriter.java:134-152`: transfers composed per declared type; `compile-ladder/rung-natives-hard/SKEPTIC.md`, "The failure mode": `badLt(2^31, 1) = true` on both paths.
- `Library/Writer.fss:38-44`, `:32-35`, `Library/File.fss:57`; `compiler/runtimeValues/FortressBufferedWriter.java:14`, `:24` and `nativeHelpers/fileOps.java:80`, `:88`, `:93`: the Java `BufferedWriter` under every writer; `rung-io-writer/REPORT.md`, "Decisions", items 7 and 8; `rung-io-reader/JUDGE.md`; review-queue items 383 and 412 under "Settled or stale".
- `perf-probes/helper-calls/REPORT.md`, sections 1, 5 and 6: the two forms byte-identical, no timing at load 20 to 25, phase 6's lever; `compiler/nativeInterface/FortressMethodAdapter.java:318`; `compiler/runtimeValues/FZZ32.java:40-48`; R-845; P-58's "is not taken"; PLAN, phase 6, decision B.
- `runtimeSystem/InstantiatingClassloader.java:2969-2991`: `MainWrapper` on the list, no helper; `nativeHelpers/programArgs.java` reads `MainWrapper.cachedArgs`; `rung-system-natives/REPORT.md`, "The static, and the loader" (`count =  0`, then `2`; walk's helper class is the application loader's).
- `FortressMethodAdapter.java:257-302` and `SignatureParser.java:45-55`: private, `<init>`, `<clinit>` and byte, short and array descriptors skipped, any other method wrapped; the refusal's message; `nativeHelpers/systemHelper.java:25`: `setFinalStatic` is package-level, in a class no binding names.
- The tests named in the key exist: `NativeHelperRaiseWalk.fss`, `HelperRaiseMessageCompiled`, `HelperRaiseSingletonCompiled`, `OneLibraryCatchHelperRaises`, `OneLibraryRunHelperRaiseSingleton`, `XXXNativeHelperOverloadedNN32Compiled`, `NativeHelperFamilyNN32Walk`/`Compiled`, `NativeHelperTransferCompiled`, `NativeHelperProgramArgsPassedCompiled`, `NativeHelperPrivateUnmappedCompiled`, `tests/printing/ConcurrentPrinting.fss`.

Two small discrepancies found, not used by any key: F-330 cites `NamingCzar.java:492-493` for the reader and writer entries, which stand at `:491-492` at the base; `rung-system-natives/REPORT.md` cites `mustUseSystemLoader` at `:2897-2919`, which F-337 gives rightly as `:2969-2991`.

`fill.py` fills `questions.md` from the base with every placeholder resolved (14 entries quoted, F-298 twice).

## Decisions

- Six scenarios, not five: scenario 6 rests on two entries that stay, but each has a condition deep in it (F-106's package methods; F-337's meaning) that a rewrite in place can shorten.
- The scenarios are numbered 1 to 6 for this chunk alone; the pilot numbered its new ones after the twelve of 2026-11-24, but no scenario here is one of those, and the chunks' tests are run apart.
- No README in `tests/natives/`: the brief names three files; this report holds what the pilot's README held (the entries, the map's dispositions, the placeholders of copy q).

## Final message

Chunk natives: 6 scenarios, total 18. Entries: 1. F-321, F-322, F-299; 2. F-24, F-336; 3. F-308, F-298; 4. F-330, F-332; 5. F-301, F-180, F-298; 6. F-337, F-106. Base 4858da4d8e4fa1e121ab551b5164081767d8f80f; committed in the commit that adds this file (`git log -1 -- explorations/coordinator/overnight-2026-12-04/tests/natives.md`).
DONE
