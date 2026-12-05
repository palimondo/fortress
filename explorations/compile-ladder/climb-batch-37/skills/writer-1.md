I brought the fortress-repo skill in line with climb batch 37's landing, in two commits. Nothing is pushed. The lint script reported no hits on any changed file before either commit.

## Commits

- `986923891`: "fortress-repo: climb batch 37's landing, the orientation update installed". It changes `revival-changes.md` and `sources.md`.
- `a81fe0dc4`: "fortress-repo: climb batch 37's landing, the other parts brought in line". It changes `compiler.md`, `library.md`, `tests-writing.md`, `build-and-caches.md` and `sources.md`.

## The orientation sections that I installed

The judge gave "install" to all seven sections and held none. So I copied the judged text over `revival-changes.md` whole. The file went from 34,489 to 34,240 bytes. Four sections changed:

- **Opening:** "a ledger row" now reads "a ledger row (R-N)".
- **Traits and objects:**
  - R-1070's sentence keeps its condition: "returns `self` at `X`".
  - The workarounds for R-1070 and R-1094 are cut.
  - The sentences on R-695, R-1050, R-1051 and R-1052 are cut, because those rows are fixed.
  - "(defined below)" is added after the first use of "self-typed trait".
  - "A valid pair" is made precise.
- **Reductions and comprehensions:** R-436's bullet now says "written or declared" and "empty or filtered".
- **Implementation limits:** a new paragraph on R-609. Under walk, `[:b:c]` takes the wrong elements and gives no error.

In `sources.md` I added a new section, "Climb batch 37's landing, 2026-12-05". It gives these lines and names the earlier lines that they supersede. As the judge asked, the R-436 line also names its two older sources.

## Each sentence changed in the other parts

- **`compiler.md`, "What the compiled path cannot compile yet":**
  - It said that a tuple holding `Any` there crashes the code generator. That was fixed.
  - Now: "Where an element of a tuple or an arrow there is itself a tuple or an arrow, the code generator crashes (ledger R-1158)."
  - Grounds: R-889 and R-1158, F-268, and `CodeGen.java:6758` and `:6787`, which I checked.
- **`compiler.md`, "Natives":**
  - It said that private methods are wrapped too.
  - Now: "wraps every method of a class that it is given, except the private methods … So give every method of a helper class, except a private one, a signature that maps to Fortress."
  - Grounds: F-106 and R-368.
- **`compiler.md`, "Traps of the compiled path":** three bullets deleted whole. Each described a defect that is now fixed:
  - the untyped numeral `try` and `case` (R-1074, R-1075);
  - `atomic 1` (R-1043);
  - the value-parameter name that the export check did not compare (R-839, F-282).
- **`library.md`, "Designing a change", the export check:**
  - It said that a component's getter does not match an api field.
  - Now: "Unless the field is `hidden`, a component getter of its name and type matches it too, with a setter of its name where the field is `settable` or `var`."
  - A value parameter is now matched "by its name, its place, its type and its modifiers other than `var`".
  - Grounds: R-842, R-839 and F-282.
- **`library.md:38`:** its pointer said "(`compiler.md`, "Traps of the compiled path")". That bullet is gone, so it now says "(the export check, below)".
- **`library.md`, the `SUM` bullet:**
  - It named only a written static argument, which was narrower than the installed orientation.
  - Now: "With a static argument written, or a declared type, that is not a number type …".
  - Grounds: R-436, and the judge's condition 3.
- **`tests-writing.md:45`:**
  - It said that a static error of "a phase before the run" counts as a refusal at load. A syntax-check refusal does not count.
  - Now: "a phase after the parse and before the run".
  - Grounds: F-383 as narrowed, and R-1160.
- **`build-and-caches.md`, the parser directory term and the removal paragraph:**
  - The term said that a run "never deletes it". A run now deletes it when its JVM exits, and a JVM killed with SIGKILL leaves it.
  - The removal paragraph now adds: "before a run deleted its own. A run killed with SIGKILL still leaves its directory." The instruction to remove these directories stays.
  - Grounds: R-702, and `RatsUtil.java:141-143`, which I checked.

## Sentences already true, so not changed

- `build-and-caches.md:31`, on why our setup lines leave out `env.sh`'s sweep. It is still true.
- `gate.md:32`: "deleting `/tmp/fortress*rats` can break other live runs". It is still true, and the step stays.

## Decisions not taken

- **`compiler.md:78`, "an abbreviated type there … refuses".** F-268 says that an array type reaches the code generator as a trait type, and that no run shows whether it compiles. The admission flagged this sentence, but the landing's list did not name it. Choices:
  - leave it (taken);
  - cut "abbreviated type";
  - add "not run".
- **The judge asked for `import List.{...}` in `tests-writing.md`:** under walk, a list literal needs it. This is a new rule, and the landing did not make it. Choices:
  - leave it to the coordinator (taken);
  - add one sentence to "A test program".
- **R-932's ruling in `library.md`:** a native array's subscript is unchecked by design. The admission asked for it, but no sentence of the skill says otherwise, so nothing is false. Choices:
  - add nothing (taken);
  - add it to "The curator's decisions on the library".

## For the coordinator

- **Another skill made false:** `cloud-container/references/machine.md:14` says the parser folders are files "that the work never deletes". A run now deletes its own unless it is killed with SIGKILL.
- **New traps, with no sentence added (P-180: a defect is fixed, not taught):** R-1156, R-1157, R-1158, R-1159, R-1160 and R-1161.
  - R-1158 is now named in `compiler.md`, as the landing's list asked, without a workaround.
- **Points about how tests are written, with no sentence added:**
  - R-1160: a syntax-check refusal cannot be asserted by a walk `.test`.
  - F-383 and F-415: a library `fail` is asserted only as a stop at load.
  - A compiled refusal test with the `XXX` prefix stays green. `tests-writing.md` defines an `XXX` test differently, and its search for tests to promote (`:122`) does not expect this case.
- **Points about how agents work, not about the tree:**
  - run 2's record, to be read again;
  - review-routed.1 and `tests/NativeArraySubscriptBoundsWalk.fss:8`;
  - the base build `/home/user/fortress-base37b`;
  - the batch script and its manual (process findings 2 to 5).
- **Faults of the data:**
  - The landing's list gives `compiler.md:145`, `:150`, `:168`, `:84` and `:129`. In the tree these sentences are at `:139`, `:144`, `:161`, `:78` and `:123`. I found each one by its words.
  - F-415 no longer exists in FACTS. Its claim about tests is now in F-383.
---
session d1542a59-3590-46bf-a2b1-4b60c4242946 turns 54 cache writes 114353 reads 3741775 output 22384 labels {'ephemeral_1h_input_tokens': 114279, 'ephemeral_5m_input_tokens': 0}
