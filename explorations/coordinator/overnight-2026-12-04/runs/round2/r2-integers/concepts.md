<!-- The terms that the entries of the re-sort's round-2 chunk "r2-integers" use and that a reader needs defined for every worker, with where each should be defined; and the skill or tool sentences that the chunk finds false. -->

# Concepts

- **the compiler's prelude**: the compiled path's own library (`CompilerLibrary`, `CompilerBuiltin`), which the compiled path reads until the switch-over. Used by F-124, F-132, F-263, F-305, F-326, F-331, F-403 and F-411. Define in the `fortress-repo` core, beside "one library".
- **the switch-over**: the planned change by which the one library becomes the compiled path's prelude and the compiler's prelude is deleted. Used by F-326 and F-331. Define in the short orientation that replaces the revival part.
- **the gate's suite list**: `compile-ladder/gate/suite-compiled.tsv`, the walk programs that the gate runs on the compiled path, each under the prelude or the one library, each passing by its own verdict. Used by F-132, F-403 and F-411. Define in the `fortress-repo` core, "The gate".
- **fork** (as in "fork E1", "fork B1") and **a default that the curator has not decided**: a choice point that a climb batch's plan lists, and the default that a rung takes there. Until the curator decides, the landed form stands, and a change of it is the curator's to decide, not a worker's. Used by F-403 and F-411. Define both in the `fortress-repo` core, beside "curator".
- **rung**, **skeptic** and **climb batch**: a climb batch is one round of the revival's work; a rung is one unit of work in it, with its report under `compile-ladder/rung-*/`; a skeptic is the agent that reviews a rung by its own probes. Used by F-331, F-403 and F-411. Define in the short orientation that replaces the revival part.
- **low-bits names**: `narrow`, `widen`, `signed`, `unsigned` and `big`, the conversions that keep the bits and raise nothing. Used by F-132, F-263 and F-331. Define in the `fortress-repo` core, "Numbers".
- **the numeral fold**: the desugarer's computation of an expression of numerals alone into one constant before the checker runs. Used by F-263. Define in the `fortress-repo` core, "Numbers".
- **safe-bound table**: the largest `n` at which a `CHOOSE` helper's fast path cannot overflow, for each `k`. Used by F-305 alone; the entry names it and the report defines it.

- **It builds P-N** (the judge, from the second cold read): an entry's mark that the fact is the built form of the curator's decision P-N. The second cold reader read it so, and found no definition in the skill. Used by every entry of this chunk. Define in the `fortress-repo` core, "The record".
- **fork**, against the skill's other sense (the judge, from the second cold read): `references/compiler.md` defines "to fork" as running as tasks that can run at once; the entries' "fork E1" and "fork B1" are choice points of a batch's plan. The definition above names both senses, so that a reader of the compiled area does not take one for the other.

The cold reader found four of the terms above already in the skill: the compiler's prelude, the switch-over, the gate's suite list and the numeral fold (`SKILL.md`, `compiler.md`, `gate.md`). The skill writer checks them there before adding any.

## For the skill writer

None found false in a skill. For the coordinator, a tool file: `explorations/coordinator/tools/orientation/regression/key.md:661`, "The compiled run of `≡` on two booleans is in no gated test", is false: the gate's suite list runs `tests/BooleanEquivalenceWalk.fss` under the one library (F-403).
