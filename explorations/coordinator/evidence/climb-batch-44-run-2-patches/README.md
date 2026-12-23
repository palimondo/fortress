# The finished patches of climb batch 44's run 2, on run 1's tree

Which patch a rung of run 2 takes, and what the patches do to each other. Tried on 23 December 2026 on the rehearsal's tree of run 1 (`affe864fca`): all of them on one tree, one commit for each, in the order of the manifest, built once, with both libraries.

## Which patch for which rung

Each rung's patches apply on run 1's tree alone, in the order given, with `git apply --index`. The paths are under `explorations/`.

| rung, step | patches | fitted? |
|---|---|---|
| A2 | `perf-probes/batch-44-trials/patches/`: `A3-1-tests`, `A3-2-code` | as they are |
| A, one step more | **`A/typecase-variable-1-tests.patch`, `A/typecase-variable-2-code.patch` here** | new: A2 lets programs through that die of it (below) |
| F1 | `perf-probes/batch-44-trials/patches/`: `F1-1-tests`, `F1-2-code` | as they are |
| G1 to G3 | `perf-probes/dying-programs/patches/`, 1 to 6 | as they are |
| W4 compiled | `perf-probes/batch-44-trials/patches/`: `W5-1-tests`, `W5-2-code` | as they are |
| M1 | the same folder: `M1-1-tests`, `M1-2-code` | as they are |
| E1 | the same folder: `E1-1-tests`, `E1-2-code` | as they are |
| B3 | **`B/7-any-is-one-type.patch` here** | its checker hunks are in `DeclarationChoice.scala` now, line for line; the rest is unchanged |
| B4 | **`B/8-equals-by-value.patch` here**, after B3's | the hunk of `tests/XXXNumeralBesideAnyWalk.fss` is written again; the rest is unchanged |
| K3 | `compile-ladder/plan-44/probes/array-witness.patch` | as it is |

They apply too on the branches of C, J and D as they stood at 22:01 UTC, B's on D's.

**The hunk written again.** Main's test had gained a function over a type parameter, `a = 7`. With `=` by value its answer is the same on both paths, so it moved to `NumberMixedEqualityWalk`, as numbers that compare equal. What stays of the accepted difference is asserted with `a SEQV 7` in its place.

**What a kept answer reads (B3).** The new clause reads the type of the value, the type of the parameter, and whether that is a varargs one. All three are in `QuestionShape` already, so the key does not change. `programs/MeetOneCallTwice.fss` asks the same questions twice, with other numerals and with constants that the fold wrote. It passes also with the two commits that D's worker made after the rehearsal, 81ed400f52 and 7643765e13, whose key tells a quotient from a negated constant.

## What they do to each other

**In the text, one place:** G and M in `CodeGen.methodCall`. `gather/methodCall-g-m.txt` has the lines that take the place of both sides. Everything else applies in the manifest's order.

**In what they do, none hurts another.** The programs `programs/Meet*.fss` each put two or more rungs' changes into one call or one expression. All pass compiled against the one library. Under the interpreter they pass but for the two that hold W's override at `Any`, which it refuses until W's other half is in.

| program | rungs |
|---|---|
| `MeetTuplesAndNumerals` | A and B3 |
| `MeetReceiverAndNumerals` | G and B3 |
| `MeetOneCallTwice` | run 1's D and B3 |
| `MeetOverrideAndReceiver` | G and W |
| `MeetOwnTypesAndRest` | M with W, G, B3, K and A |
| `MeetEqualityByValue` | B4 with A, G and K |

**Without B4,** which waits for the curator's word (review-queue item 714), the others stand as they are. No patch needs it, the library compiles, and all but the last program pass, with the tests of B3 on both paths. `XXXNumeralBesideAnyWalk` and `NumberMixedEqualityWalk` then stay as main has them, and do what they do there.

**One thing that a patch uncovers.** `(e, f) = typecase i of m: ZZ32 => (m, 2) else => (i, 2) end` is refused today, with a message. With A2 it compiles, and dies as it loads, 'Unable to read serialized data for Intersection'. The cause is older than A2 and wider: the checker gives the clause's variable the type `AND(ZZ32, ZZ32)`, the clause's type met with the selector's, and leaves it so. Any tuple that holds the variable then dies, on main too (`programs/TypecaseNameInTuple.fss`; the interpreter runs it). It is a sixth route of ledger R-559.

The patch in `A/` gives the variable the clause's own type where that lies below the selector's: one function of two lines in `Misc.scala`, at three places. It also makes `(m, m)` beside `(i, i)` compile, which is refused today, and `XXXTupleClauseSpreadRungG`, the program of ledger R-340, which loses its `XXX`. So A edits `Misc.scala` too, some 350 lines above M's line.

**What stays as it was, seen on the way.** A2 cures a tuple with a numeral beside a value only where the numeral's default has the value's type. `if c then (n, 7) else (7, n) end` for a `ZZ64` `n` is still refused, though the single `if c then n else 7 end` is a `ZZ64`. And R-1694 still dies: a pair with an `RR64` in one branch and a numeral in the other.

## What ran

| what | result |
|---|---|
| `ant compileAll` on the tree of all | BUILD SUCCESSFUL |
| `library-build.sh`, both libraries from empty caches | complete |
| the prelude's class files against run 1's | 583 compared, 0 differ |
| the one library's fourteen jars against run 1's | twelve are the same. `RangeInternals` differs in two classes, G's; `FortressLibrary` differs, whose source B4 and K edit |
| the compiled tests of A, F, G, W and E, with the team's `XXX1i` | 15 of 15 |
| the one library's tests of G and M | 4 of 4 |
| ten interpreter tests of B, G and K, under the interpreter | 10 of 10 |
| nine of them compiled against the one library | 9 of 9 |
| E's three programs a second time, edited, so that the store gives their interfaces | the same verdicts |
| `DeclarationChoiceJUTest`, `KeptChoiceJUTest` | 4 and 7 |
| `link-check.sh` on both caches folders, and on a run of a program of G and B | nothing new |
| the one library from nothing with A's new patch | its fourteen components compile. Eleven classes differ, in five jars: ten lose casts of a clause's variable, and the eleventh names its type in the table of local variables |
| A's new patch, on the tree of all: every test of `compiler_tests/` and `one_library_tests/` whose program has a `typecase` | 165 of 166, and 90 of 90. The one is `XXXTupleClauseSpreadRungG`, whose program now passes; the patch promotes it |

Not run: a whole suite, step 7, the count and distance stages, microGPT, and the checker's time.
