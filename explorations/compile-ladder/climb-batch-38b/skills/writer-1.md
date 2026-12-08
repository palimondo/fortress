I brought the `fortress-repo` skill in line with climb batch 38b's landing in one commit, `c98d995025`. Nothing was pushed. The lint found nothing in the four changed files.

The orientation's admission let in no entry, so its judge did not run. Nothing was installed, and `revival-changes.md` is unchanged.

## The changes, with their reasons

**1. `compiler.md`, "What the compiled path cannot compile yet"**
- **Was wrong:** the text said that the code generator crashes when a tuple or arrow static argument holds another tuple or arrow, as `Holder[\((String, ZZ32), ZZ32)\]`. That crash is fixed (R-1158, `f887682bd`).
- **Now says:** "With a tuple or an arrow type there, as `Holder[\(String, ZZ32)\]`, a generic dispatch that reads the static argument dies at run time, as `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` does (ledger R-1300)."
- **Ground:** F-268, R-1300, and the test `compiler_tests/XXXTupleStaticArgDispatchCompiled.test`, which exists.

**2. `compiler.md`, "The checker's gaps", the Return Type Rule bullet**
- **Was wrong:** two passages said:
  - the checker does not check an object expression's getters or dotted methods against the inherited ones, so a worker had to check them by hand (R-1097);
  - the checker wrongly refuses a narrower return type below a self-typed trait (R-1094).
- Both rows are fixed by `500cfd04c`. I removed both passages and widened the sentence before them.
- **Now says:** "The checker also applies the rule where a type or an object expression redeclares an inherited getter or dotted method at the same parameter types, with each receiver read as the type that declares it."
- **Ground:** F-394 and F-442.

**3. `compiler.md`, "Natives", the wrapper generator paragraph**
- **Was wrong:** the paragraph had two faults.
  - It named only private methods as skipped.
  - It said that only the wrapper generator refuses an unmapped type.
- **Now says:** "It skips a method declared `private`, a constructor, a static initializer and a method with a `byte`, `short` or array type. If a wrapped method has a type with no Fortress counterpart, the whole import fails: at the import for a type of another Java package, as `java.util.List<?>`, and at the generator otherwise. So give every method of a helper class that the generator wraps a signature that maps to Fortress."
- **Ground:** F-106 and R-368. I checked the skips in the code: `FortressMethodAdapter.java:257-275` and `SignatureParser.unsayable` (`:45-55`).

**4. `tests-writing.md`, "How a defect is recorded", way 3 (a new note)**
- This rule was in F-441, which the record landing removed.
- **Adds:** "A refused Java import is such a defect: the refusal stays in its JVM and fails the later compiled tests there (ledger R-1299)."
- **Ground:** R-1299 and F-106.

**5. `worktrees.md`, "Running the old code" (a new note)**
- **Adds:** "If the test's apis are new in `ProjectFortress/test_library/`, the old code does not find them, because it searches the base build's folder. Then copy the program and its apis into one folder under your `tmp/`, and run the program from there."
- **Ground:** `rung-walk-overrides-imports/REPORT.md:187`. The task named sections 13 and 14, but the rule is at line 187 of that report.

**6. `sources.md`**
- The two lines of climb batch 34b's landing that cite F-396 for the walls now cite F-443 (lines 1514 and 1520).
- A new section, "Climb batch 38b's landing, 2026-12-08", has one line for each change above.

## Lines of the data that needed no change
- **The curator's decision P-33, repointed to F-443:** no sentence of the skill cites F-396 for the walls. Only the two `sources.md` lines did, and I repointed them.
- **`SKILL.md`'s sentence "fails at some constructs that walk runs":** it is still true.

## Decisions not taken
- **The R-1300 limit:** I wrote only the limit, with no workaround, because P-180 says that a defect is fixed, not taught.
  - Alternative: cut R-1158's sentence and add nothing. Then the section would not name a wall that F-268 records.
- **Change 3 is a little longer than the text it replaced.** F-106's extra skips are new content that the data asked for.

## For the coordinator
- **Traps of a ledger row, with no sentence added (P-180):**
  - R-1166, at `compiler.md` "Traps", near R-1080. A pair-valued call at a parameter of type `Any` passes only the second element. In a `try` with a `catch`, the JVM's verification fails.
  - R-340, at the `label` and numeral bullet. A `typecase` clause that ends in a numeral at a declared type meets R-340 at the link.
- **Sentences of other skills that the landing made false (outside my scope):**
  - `coordinator/references/delegating.md:75`, the `/clear` bullet. A `/clear` does not stop or hang a running Workflow run; the run goes on. Followed again, the current rule would stop a live run.
  - `coordinator/references/sources.md:516` must be rewritten with that bullet.
  - `cloud-container/references/stops.md:55`, "a Workflow run that it hung can be resumed", is false for the same reason.
  - `cloud-container/references/sources.md:136` must be rewritten with it.
  - `cloud-container/references/machine.md:6` owes a note on the new JDK, 25.0.5.1, and its `_JAVA_OPTIONS`. Timings across the container's rebuild must be read with that in mind, as F-240's count stage (75 s against 109 s).
- **Points of the data that are for the coordinator:** the items C80 to C87 of `diff.md` (step 7's list, tools and manual, run 3's record and R-1302, the one question for items 637 and 638, the boot note, FACTS's growth).
- **A fault of the data:** C74's ground names sections 13 and 14 of rung V's report, but the rule is at line 187 of that report.
---
session 4eb3e269-bfd2-4189-b41a-6d0516b55c63 turns 41 cache writes 81953 reads 2293732 output 15315 labels {'ephemeral_1h_input_tokens': 81899, 'ephemeral_5m_input_tokens': 0}
