I worked through all 26 flags of the cold read and committed the result as `0aa47bff16`. The lint passes on every changed file, and I did not push. I fixed 24 flags, two of them by deleting a sentence that taught a defect, and left 2, both explained below.

## What a worker would have done wrong, and what the text now says

**A dotted and a functional method of one name (`SKILL.md`, `interpreter.md`)**
- A worker could not tell whether such a pair is allowed when one declaration holds both methods. "still" read two ways, and "body" was never defined.
- I deleted the sentence in `SKILL.md`. It taught a defect, and the rule "one type must not have both" stays.
- `interpreter.md` now names the two declarations that the refusal needs: the type's own and a supertype's, or two supertypes'. It says that the load of a pair from one trait or object goes against the specification (R-1516).

**Walk's load check (`interpreter.md`)**
- "Declarations below both" could mean "later in the file". It now says "more specific than both". A generic declaration now "covers every type within its bounds".
- The two pairs of different lengths stood inside the list of pairs that keep the team's messages. They also gave no outcome, so a worker could not write the test. I moved them beside the generic pair, which works the same way. The text now says that walk reads the one parameter as the tuple of the other's parameters. It gives the refusal and its message: `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32` fails the Return Type Rule (F-27).
- The pointer "(below)" led nowhere, so I removed it.
- "It types the type's own methods" did not say what changes. It now says that a method that leaves out a parameter type takes it from the abstract declaration that it implements, and is not compared at `Any` (F-435).
- The team's-check item still sent the newly checked pairs to the team's messages. It now reads "a pair that is none of these, and not a pair that walk checks by the three rules above".

**Native bindings (`compiler.md`)**
- The text now names the seven types instead of a count.
- A worker who moved a binding over the 8- or 16-bit types had no test values. The values are now given: negative for `ZZ8` and `ZZ16`, and at least 2^7, 2^15, 2^31 and 2^63 for `NN8`, `NN16`, `NN32` and `NN64`.

**The checker's gaps (`compiler.md`)**
- At a dotted tie, a worker could not tell which method runs. The text now says that the checker chooses the method that overrides the others, and refuses the call otherwise (F-408).
- At a size condition, "a call can infer or write" now reads "whether the static arguments are inferred or written".
- "A constructor's written call" now reads "a constructor call whose static arguments are written". It counts as its type's use (F-547).

**The 8- and 16-bit types (`library.md`)**
- The bullet told a worker to use a `bitsAs` getter in place of a low-bits function. That was misleading. Each of the four has exactly one `bitsAs` getter, which keeps its width and changes the sign. I checked this in `FortressBuiltin.fsi:208`, `:275`, `:341` and `:410`. The text now says so.
- "Run among nine" now reads "each integer type has a checked getter into each of the nine".
- `array2` gives neither a `Vector` nor a `Matrix` at these types.

**Type aliases (`library.md`)**
- "By their text" could mean that spacing counts. The text now says "the two parsed declarations as written, without expanding a type alias in them" (F-550).

**Timings (`gate.md`, `tests-running.md`)**
- "By the machine" now reads "depending on the machine".

**`revival-changes.md`**
- The opening now reads "A sentence that gives a POSITIONS entry (P-N) states a rule that the curator set in that entry."
- I deleted the instruction to test the operator refusal with an empty cache. It teaches the worker to live with R-342. The pointer to `interpreter.md` stays.
- "At its own type" now reads "at the type that it has without an expected type".
- "With numerals multiplied out" now reads "after numeral arithmetic". The old words suggested that only products are computed.
- The size condition said that the checker checks it only at the call. It now names a type's use, a coercion and a call, and says that walk checks it where it instantiates the generic type or function. Walk's check of a function's condition is shown by R-1588's message.
- A numeral coercion's static argument now "converts as a numeral does at a place that fixes a type".
- A folded quotient is now an `RR64` "where any numeral in the expression has a radix point". I checked this in `IntegerLiteralFoldingVisitor.java:192`.

## Flags left, with reasons

- **`revival-changes.md:103`, the getters of the four types:** I added nothing. The admission test bars it: the admission reads `:103-107` as true, and names `library.md` as the four types' home. That part now states their getters and their missing low-bits functions.
- **`compiler.md`, what walk does at a dotted tie:** the record says nothing about walk's choice there, so I added no sentence.

## Decisions not taken

- **The constructor call with inferred static arguments:** I left it unstated. The checker decides it at the call, and that is the open gap R-1585, so stating it would teach the defect. The alternative is to state it with R-1585.
- **`library.md`'s "into no float: write `x.asRR64`":** I kept it. It may read as a workaround for R-1565, which waits on the curator. The alternative is to cut the clause.

## For the coordinator

- **R-342:** I cut the orientation's instruction to test with an empty cache. `interpreter.md:123` still teaches the same thing. That line was not in my scope.
- **R-1516:** the one-body pair loads on both paths, and the curator has not yet decided whether that is allowed.
- **R-1585:** the checker decides an inferred constructor call's condition at the call.
---
session 52c00052-0257-4c90-b106-8c3ced6115b1 turns 43 cache writes 51095 reads 3730997 output 20857 labels {'ephemeral_1h_input_tokens': 51061, 'ephemeral_5m_input_tokens': 0}
