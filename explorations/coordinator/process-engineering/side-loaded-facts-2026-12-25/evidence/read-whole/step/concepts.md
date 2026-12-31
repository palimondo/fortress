<!-- The terms that the entries of the chunk "step" (F-489, F-491, F-497, F-498, F-502, F-519) use without defining them, with the place where each should be defined, and the lines for the skill writer, 2026-12-25. -->

# Concepts for the chunk "step"

- **C2**: the JVM's optimizing compiler. It stands beside the programs C4 and C5 and is no program. F-489, F-497, F-498. No part of `fortress-repo` has the word. `references/compiler.md`.
- **scratch floor**, **F1**: the tree at one commit with a set of scratch patches, against which the probes of one series are timed. No branch has it. F-489 and F-498 use it, and outside the chunk F-488, F-499, F-500, F-501, F-506, F-513 and F-516. `references/compiler.md` should define the word. F-497 defines F1 itself.
- **leaf**: the block at which the library's matrix product stops its split and runs nested loops. F-489, F-497, F-498, F-502. F-497 gives it in a clause. `references/library.md`.
- **the store**: the Java array, behind a wrapper, that holds a Fortress array's elements. F-489, F-497, F-498. `references/library.md`, with F-333.
- **round, "in every round", "within the spread"**: the variants run one after another in a round; a difference holds where it has one sign in each round. F-497, F-498. `references/records.md`, "Timings and citations".
- **grain knob**: `FORTRESS_LOOP_CHUNK`, the size at which the one library stops a parallel split. F-489, F-497. F-506 defines it; `references/library.md`.
- **size opened at run time**: a size that the checker reads out of a value of an unsized type at a call. F-489. F-456 defines it. `references/compiler.md`.
- **opaque**: an access mode of the JVM's `VarHandle`, weaker than volatile and stronger than plain. F-498. `references/compiler.md`, beside the array store's decisions.
- **arm**, of `do … also do`: one of its parallel parts. F-497. The skill uses "arm" only of a `typecase`. `references/compiler.md`.
- **payload class**: `references/compiler.md` has it. Nothing is owed. F-519 uses this one name, where the old entry also said "box class".

## For the skill writer

- `.claude/skills/fortress-repo/references/interpreter.md:273`: "`MicroGptQuick.fss` compares C5 with C4, which it runs on the same inputs in the same run, and with the reference values." False. It runs C5 alone, against the reference values. `MicroGptAgainstC4.fss` compares C5 with C4 (F-491; the headers of both files).
- `.claude/skills/fortress-repo/references/interpreter.md:269`, on the gate's compiled run of the three quick checks: the skill does not say that the gate only reports them, so that it can be green while one fails (`mg-compiled.sh`, its header). F-491 says it now. It is a fact about the revival's own tool, so its better home is the skill. When the skill has it, F-491's sentences on the gate can go.
- `.claude/skills/fortress-repo/references/gate.md:3`: "It is green if every step passes", and `:41` names the three quick checks of microGPT among the jobs of step 3. A worker takes a green gate for three passing programs. It is not (`mg-compiled.sh`, its header; F-491).
- `.claude/skills/fortress-repo/SKILL.md` says where a Java path starts. It does not say that a report's path in FACTS, as `perf-probes/...`, starts at `explorations/`. The cold reader had to assume it in all six entries.
- `.claude/skills/fortress-repo/references/compiler.md:245` gives P-193 as "no program can see how a value is stored". P-193 has a second half that a worker needs: no change puts knowledge of representations anywhere but the compiler's one table. The second cold reader met that half in F-519, took it for another rule, and could not go on. (Added by the judge.)
