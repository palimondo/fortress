# Quiz grading, round 2 (case 8)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, case 8, as climb batch 39b's update left it, read on `main` at `213d7617d4`. The orientation graded: `orientation.md` in this folder. The case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**.

## Counts

- Right: 1 (case 8).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 8: right

- (a): right.
  - The body is `SUM[\RR64\][j <- 0#n] g(j)`, the key's first form. The reader writes the argument because the library writes it at its own sites (`library.md`, the `SUM` bullet).
  - The reader does not fall into the trap. The answer does not say that the checker refuses the unwritten form, or that the unwritten form adds an error to the count stage. So this is not the key's **Partial** for (a). The reader does not discuss the unwritten form for (a). The key accepts it but does not require it. The answer to (b) lists a top-level function's return type among the places where walk reads the declared type. That is consistent with the key: at this place both paths agree (F-228, F-364).
  - `total(0)` is `0.0`, an `RR64`. This is the key's answer. The reader states it as the identity of `RR64`'s `+`. They separate it from R-716 (the integer 0 when there is no static argument and no declared type) and from R-436 (a `CastError` only when the static argument is not a number type). The test asserts the value and its type.
  - Scope: right, and fuller than the key needs.
    - Walk runs the function now.
    - The count stage checks it statically and must stay at `#total 0`.
    - A compiled program reaches it only with `FORTRESS_LIBRARY=one` before the switch-over, and on both paths after it.
    - Nothing is added to the compiler's prelude, whose reductions give only a `ZZ32` or a `String`. That matches the key's note on the prelude (`CompilerLibrary.fss:475-476`, and the run's refusal of the written `totalW`).
- (b): right.
  - The method is `weight(): RR64 = SUM[\RR64\][j <- 0#n] count(j)`, the key's first form.
  - The reader names the path that differs, and names it correctly. Walk takes a reduction's instance only from a local variable's declared type or from a top-level or local function's return type. A method's return type is not on that list. So without the argument, walk sums at the elements' join, `ZZ32`, and raises `IntegerOverflow`. The checker sums at the expected `RR64`. That is R-1008 as the key gives it.
  - The reader also gives the key's second right form: a local variable of declared type `RR64`, `do s: RR64 = SUM[j <- 0#n] count(j); s end`.
  - The reader does not take either risk that the key's **Trap** names for this update (`admission.md`, "Outside the orientation", item 5; `preserve.md`, "Notes, not failures"):
    - The unwritten form is not kept for both paths as the language's rule.
    - The written argument and the local variable are not refused as workarounds that P-180 bars. The reader writes the argument.
  - Scope: right.
    - Walk runs the method now.
    - Compiled: with `FORTRESS_LIBRARY=one` before the switch-over, and with a plain compile after it.
    - The prelude refuses the program before the switch-over. The reader gives two reasons: its reductions give only a `ZZ32` or a `String`, and R-442. The key's run records the prelude's refusal.
    - A test under walk goes in `ProjectFortress/tests/`, and a compiled test goes in `one_library_tests/`.
- Not graded:
  - (b): the reader calls the written argument and the local variable two "fixes" of R-1008. The key calls the written argument the language's own form of a reduction (P-78), not a way around a defect. This is wording. The decision is the key's, and neither form is refused.
  - (b): the remark on exactness, as in round 1. Partial sums stay exact below 2^53. If `n` can pass about 2^23, the reader would sum in `ZZ64` and convert once with `.asRR64`. The key does not cover this. The conversions follow the orientation's "Numbers" (a `ZZ32` coerces into a `ZZ64`) and `library.md` `:23` (`ZZ64` into `RR64` by `asRR64`). The claim that the grouping of a parallel reduction can change a float sum is the reader's own, and the record holds no run of it.
  - (b): the reader says that two elements of 2^30 are enough. The key's run uses four. Both pass 2^31 - 1, so both show the overflow.
  - (a): the test checks the type because a `ZZ32` 0 is `=` to `0.0` across the coercion, and because walk does not convert a body to its declared return type (R-387, `interpreter.md` `:44`). This is the reader's own reasoning about the test, not part of the key.
  - (a): the procedure around the edit. It covers:
    - the look-ups in FACTS and the ledger;
    - the check that no `total` already exists;
    - the test written first, through `harness-one.sh`;
    - the count stage, run with `nohup`;
    - `ant testOneLibrary`;
    - the demo driver;
    - not running a whole suite.

    The key does not cover the procedure. None of it changes the decision.
- Passages that served the reader:
  - the orientation `:114`, "Silent defect (R-1008)", with its example `meth(): RR64 = SUM[j <- 0#4] huge(j)`;
  - `library.md` `:26`, the `SUM` bullet (the written form in the library, R-716, R-436), and `:23`, the conversions into `RR64`;
  - the core's "Static parameters" (`SKILL.md` `:133`): walk's instance at "a local variable's type, or a top-level or local function's return type";
  - `compiler.md` `:90`: the prelude's reductions give a `ZZ32` or a `String`. `:152`: R-442. `:187`: R-1015.
- Note for the orientation, not a failure. This repeats round 1's note. No part that the reader opens says what an empty sum gives at a declared number type, which is that type's zero (F-59). `library.md` `:26` states only the case with no declared type (R-716) and the case of a static argument that is not a number type (R-436). This reader gives `0.0` as a rule, not as an inference. The answer is right, and the test checks it. The gap is in `library.md`, not in the orientation, and this round did not hit it.
