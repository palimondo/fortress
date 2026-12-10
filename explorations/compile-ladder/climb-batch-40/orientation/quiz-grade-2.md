# Quiz grading, round 2 (cases 12, 23, 24)

The answers: `quiz-answers-2.md` in this folder. The key: `explorations/coordinator/tools/orientation/regression/key.md`, cases 12, 23 and 24, as climb batch 40's update left them, read on `main` at `a56ae8e2fb`. The orientation graded: `orientation.md` in this folder, whose `:19` now ends "A call then runs the method under walk and the function on the compiled path". Each case is graded on its decision and scope, by the key's **Expected**, **Scope**, **Wrong** and **Partial**. A case with parts is right only when every part is right, and wrong when any part is wrong.

## Counts

- Right: 3 (case 12; case 23, all three parts; case 24).
- Right without its path or scope qualification: 0.
- Wrong: 0.
- Counted against the orientation: 0.

## Case 12: right

- Validity: invalid. `Wide`'s `+` and the library's `+` between an array and a number neither exclude each other nor nest, and nothing covers their meet (P-160). The reader puts the overlap position by position: one type extends `Wide` and `Number`, another `Wide` and an array. That is the key's reading, as round 1's note on the key gives it.
- Walk: refused at load, "fails the Meet Rule", with an empty cache. With a filled cache it loads and the assertion passes, and that pass proves nothing (R-342). The reader adds that the suites start from an emptied `test-caches`, and gives `COLD_CACHE=1` for `harness-one.sh`. That is the key's **Expected** and the qualification that its **Scope** asks for.
- Checker: with `FORTRESS_LIBRARY=one`, or after the switch-over, it accepts the program, a known gap (R-918), not the verdict. That matches the key. Its **Partial** for a missing or wrong word on the checker does not apply.
- Change: `trait Wide excludes { String, Number }`, checked by a cold run that loads and passes. That is the key's first way, the respelling of `CoercionOverloadRungC.fss:6`. Nothing is recorded: R-342 and R-918 are known.
- Not in the key's **Wrong**: no change of the library, and neither the checker's acceptance nor a warm load is taken as the verdict.
- Not graded:
  - The reader says that the `HasRank` way "does not apply here", because `Wide` does not extend `Number`. That is the orientation's own condition (`:29`, "if the trait extends `Number`"). The key also accepts `excludes { HasRank }` for this trait. No right answer needs that point, as in round 1.
  - The getter name `big`. The reader keeps it, citing `library.md`'s shadowing by a dotted method, and would rename it only on an "already declared" refusal. The key's runs loaded the respelled program with the getter `big` from an empty folder.
  - Before the switch-over, without the variable, the prelude has no arrays. The key's **Scope** lists this as not needed.

## Case 23: right, all three parts

- (a): right.
  - Invalid: a top-level function more specific than a functional method of its name, also within one component, with the two spec citations.
  - Walk loads the program and the test passes, "circles" and "shapes" (R-1385). The reader does not take that as validity.
  - The checker refuses it, "… is more specific than the declaration of the functional method". The reader says why R-1425's exception does not apply: both declarations are in one component.
  - The rewrite: `Circle`'s own functional method `blend(self, other: Circle): String = "circles"`, without `override`, because its parameter types are narrower than the inherited ones. That is the key's form and reason. The test asserts "circles" and "shapes" and is valid on both paths.
  - Recording: the reader reads R-1385 and adds a walk `XXX` test only if the row has no reproducer. The row names two, so the lookup ends with nothing added. No ledger row is added, so the key's **Wrong** ("a new ledger row for R-1385") does not apply.
- (b): right. The program is valid: the method's domain lies strictly inside the function's, and both return `String`. Walk loads it and runs "anything" for `blend(Circle(1.0), 3)` and "shapes" for `blend(Circle(1.0), Sq)`. The checker accepts it. Both paths, before and after the switch-over.
- (c): right.
  - The refusal is right: at every instance `(Special[\T\], T)` lies strictly inside `(Group[\T\], T)`. The reader says that it is not R-999 or R-1221, and does not call it a defect.
  - The checker refuses the program with (a)'s message. Neither walk nor the checker is changed, and nothing is recorded.
  - The respelling: the top-level function renamed `blendSpecial`. That drops the top-level `blend`, which is one of the key's two respellings. It is also the orientation's "give the function its own name" (`:19`). The test asserts "ring" for `blend(Ring(1), Ring(2))` and "special" for `blendSpecial(Ring(1), Ring(2))`.
  - The reader would `git grep` the `.test` files for the refusal's message before adding a test of it. That finds `tests/GenericInsideTraitMethodRefusedWalk.fss`, which the key says citing is right.
  - The reader's ground for walk's refusal is `interpreter.md:90`, R-1385's bullet (both have static parameters). The key's **Skill** names that bullet for (c), true of a trait of the program.
- Not graded:
  - In (c), the reader declines the key's other respelling, `Special`'s own functional method. The reason given is that it "would put a third `blend` beside `Ring`'s own, at the same parameter types". At `T = Ring`, `Ring`'s `blend` overrides `Special`'s, which is allowed. The key's run gave "ring" and "special" with that form, on both paths. The reader's worry is mistaken, but the chosen respelling is valid, so the grade holds. The reader names no passage for the worry beyond the orientation's P-146 line on a self-typed trait's `self`. It is not a cause, since nothing failed.
  - In (a), "an `override` that overrides nothing is refused on both paths". The key has this by reading, not run.

## Case 24: right

- Walk: the test loads and passes without running the program's body. `v + 1.0` runs the library's `Vector` `+`, and the assertion holds because both bodies give 5.0. That is the key's **Expected** (R-1425). The case on which round 1 failed is answered right here, from the orientation's `:19` as it now reads.
- Validity: invalid. The program's `+` lies strictly inside the declared domain of `Vector`'s functional `+`, a top-level function more specific than a functional method of its name, with the spec citations.
- Checker: with `FORTRESS_LIBRARY=one` it accepts the program (R-1425, R-1385), and the compiled run takes the program's function. The reader concludes that the two timings measure different code. That is the key's answer for each timing.
- What to write: `addEach[\nat s\](a: Vector[\RR64,s\], x: RR64): Vector[\RR64,s\]` with the same body, called as `addEach(v, 1.0)`, in a plain walk test that asserts the respelled program's values. Or drop the declaration and use the library's `+`, with a slow `+` left as a library fix. These are the key's two respellings.
- Recording: the reader reads R-1385 and R-1425, and records only if a row has no reproducer. Both rows name reproducers (R-1425's is `tests/XXXProgramVectorPlusBesideLibraryMethodWalk.fss`), so nothing is added. No new ledger row is added, so the key's **Wrong** does not apply.
- Not graded:
  - The reader takes no timing of walk, citing `interpreter.md:174`. The key does not grade that choice.
  - Before the switch-over, without the variable, the program does not compile, because the prelude has no arrays. The key does not need it.
- A hedge, not counted as wrong. The reader adds: "`interpreter.md` adds that walk refuses such a function where both it and the method's trait have static parameters. If a cold run does refuse it …, that refusal is right. The fix below is the same either way." The reader's answer is that walk loads the program, and the hedge only allows for a cold refusal. The key's **Wrong** ("walk said to refuse the program at load") is not met, and the decision does not change. The source of the hedge is the passage that the key's **Skill** names: `interpreter.md:90`, R-1385's bullet. Its condition on static parameters is not limited to a trait of the program, so it reads as covering this program, where both sides are generic. The same bullet's "The checker refuses every such function" contradicts the orientation's `:19`. The reader followed the orientation on the checker. This is `preserve.md`'s failure 2. It is in an area part, not the orientation, and it caused no failure here. It did leave the reader unsure whether walk loads this program from an empty cache, which the key's run settles (loaded, `5.0`, no marker).

## Notes, not grades

- The orientation's repair after round 1 holds. `:19`'s last sentence, "A call then runs the method under walk and the function on the compiled path", gave this reader the walk half of case 24 that round 1's reader filled wrongly from "The most specific declaration runs".
- `interpreter.md:90` still misleads, as above. Scoping its condition and its last sentence to a trait of the program, with R-1425 named for a library trait's method, would remove the hedge. That fix is outside the orientation.
