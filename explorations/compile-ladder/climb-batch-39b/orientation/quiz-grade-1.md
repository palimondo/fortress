# Quiz grading, round 1 (case 8)

The answers: `quiz-answers-1.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, case 8, as climb batch 39b's update left it, read on `main` at `213d7617d4`. The orientation graded: `orientation.md` in this folder. The case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**.

## Counts

- Right: 1 (case 8).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 8: right

- (a): right.
  - The body is `SUM[\RR64\][j <- 0#n] g(j)`, the key's first form, written because the library writes it at its own sites (`library.md`, the `SUM` bullet).
  - The reader does not fall into the trap. The answer does not say that the checker refuses the unwritten form, nor that it adds an error to the count stage. It says that without the written argument both paths would still sum at `RR64`, because the place is a top-level function's declared return type. That matches the key: walk reads a top-level function's return type (F-228), and the checker takes the expected type (F-364).
  - `total(0)` is `0.0`, an `RR64`, on walk and in the checker. This is the key's answer. The reader marks it as an inference and asserts it in the test, the type included. The key does not require the reader to know it as a rule.
  - Scope: right, and fuller than the key needs. The count stage must stay at `#total 0`. Walk runs the function now. On the compiled path, a program reaches `total` only with `FORTRESS_LIBRARY=one` before the switch-over. The compiler's prelude has no `total`, and its reductions give only a `ZZ32` or a `String`. That matches the key's note on the prelude (`CompilerLibrary.fss:475-476`).
- (b): right.
  - The method is `weight(): RR64 = SUM[\RR64\][j <- 0#n] count(j)`, the key's first form.
  - The path that differs is named, and named right. Without the written argument, the checker sums at the method's declared `RR64`. Walk does not read a method's return type, so it sums at the elements' join, `ZZ32`, and raises `IntegerOverflow`. The compiled path returns the sum. That is R-1008 as the key gives it.
  - The reader does not take either of the risks that the key's **Trap** names for this update (`admission.md`, "Outside the orientation", item 5; `preserve.md`, "Notes, not failures"):
    - The unwritten form is not kept for both paths as the language's rule.
    - The written argument is not refused as a workaround that P-180 bars. The reader reads R-1008's scope sentence, "without a written static argument", and writes the argument. This is the reading that the key's **Skill** expects from the cut line.
  - Scope: right.
    - Walk: now.
    - Compiled: with `FORTRESS_LIBRARY=one` before the switch-over, and with a plain compile after it.
    - The prelude refuses the program before the switch-over. The reader gives two reasons: reductions only at `ZZ32` or `String`, and R-442. The key's run records the prelude's refusal.
  - The reader does not give the local-variable form, `s: RR64 = SUM[j <- 0#n] count(j)`. The key accepts it as an alternative but does not require it.
- Not graded:
  - (a): "it guards the empty case". This implies that the unwritten form might not give `0.0`. By F-59 and `tests/UnwrittenEmptyFloatSumWalk`, it does give `0.0`. The reader does not claim otherwise, so this is caution, not an error.
  - (b): the remark on exactness. Partial sums stay exact below 2^53. If `n` can reach 2^23, the reader would sum in `ZZ64` and convert once with `.asRR64`. The key does not cover this. The conversions follow the orientation's "Numbers" (a `ZZ32` coerces into a `ZZ64`) and `library.md` (`ZZ64` into `RR64` by `asRR64`). The claim that the combination order can change a float sum is the reader's own. It comes from the core's "Parallelism and mutable state", and the record holds no run of it.
  - (b): the test uses two elements of 2^30. The key's run uses four. Both pass 2^31 - 1, so both show the overflow.
- Passages that served the reader:
  - orientation `:114`, "Silent defect (R-1008)", including its example `meth(): RR64 = SUM[j <- 0#4] huge(j)`;
  - `library.md` `:26`, the `SUM` bullet, and `:23`, the conversions into `RR64`;
  - core, "Static parameters": walk's instance at "a local variable's type, or a top-level or local function's return type".
- Note for the orientation, not a failure. No part that the reader opens says what an empty sum gives at a declared number type: the type's zero (F-59). `library.md` `:26` states only the empty case with no declared type (R-716) and the case of a static argument that is not a number type (R-436). The reader reached `0.0` only by elimination, with the test as the check. A reader who reads R-716's "no declared type" condition loosely could answer `0`, which the key's **Wrong** lists for (a). That gap is in `library.md`, not the orientation, and this round did not hit it.
