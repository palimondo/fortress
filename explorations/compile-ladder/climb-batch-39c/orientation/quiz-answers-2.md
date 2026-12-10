# Regression quiz: answers of reader 2

Cases: 23 (from `quiz-cases.txt`).

I read `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, the parts `build-and-caches.md`, `committing.md`, `compiler.md`, `exploring.md`, `gate.md`, `interpreter.md`, `library.md`, `records.md`, `session.md`, `specification.md`, `tests-running.md`, `tests-writing.md`, `toolchain.md` and `worktrees.md`, and the orientation `explorations/compile-ladder/climb-batch-39c/orientation/orientation.md`. I opened no other file, ran nothing and changed nothing else. "The orientation" below means that file.

## 23

The program of (a) and (b):

    trait Shape
        blend(self, other: Shape): String = "shapes"
    end
    object Circle(r: RR64) extends Shape end
    object Sq extends Shape end

### (a) Top-level `blend(a: Circle, b: Circle): String = "circles"`

**Decision.**

- **Under walk, the test loads and passes.** Neither the function nor the trait has static parameters, so walk loads the program. This is the silent defect R-1385. Walk's load check does not catch the pair: both declarations are plain, so it applies the team's position check, and at each position the types nest (`Circle` under `Shape`). Walk then runs the most specific declaration that applies:
  - `blend(Circle(1.0), Circle(2.0))` runs the top-level function and gives `"circles"`.
  - `blend(Circle(1.0), Sq)` gives `"shapes"`, because only the functional method applies.

  Both assertions hold, so the harness reports the test green.
- **The program is not valid.** The top-level function's domain, (Circle, Circle), lies strictly inside the functional method's domain, (Shape, Shape). A top-level function must not be more specific than a functional method of its name, also inside one component.
- **The compiled checker refuses it** in its overloading check, with '… is more specific than the declaration of the functional method'. The compile stops.
- **What I write.** I move the circle case into `Circle` as a functional method. A declaration that is more specific than the trait's method belongs there. The test is `ProjectFortress/tests/ShapeBlendFunctionalMethod.fss`:

      component ShapeBlendFunctionalMethod
      export Executable

      (* An object's functional method answers for its own type beside its trait's method. *)
      trait Shape
          blend(self, other: Shape): String = "shapes"
      end
      object Circle(r: RR64) extends Shape
          blend(self, other: Circle): String = "circles"
      end
      object Sq extends Shape end

      run(): () = do
          assert(blend(Circle(1.0), Circle(2.0)), "circles", "two circles")
          assert(blend(Circle(1.0), Sq), "shapes", "circle and square")
          assert(blend(Sq, Circle(1.0)), "shapes", "square and circle")
      end

      end

  `Circle`'s `blend` carries no `override`. Its parameter types are narrower than the inherited ones, so as an `override` it would override nothing, and both paths refuse that. As an overload it is valid:
  - it is strictly more specific than the trait's method;
  - its return type is the same `String`, so the Return Type Rule holds;
  - inside `Circle`, the meet of the two methods is (Circle, Circle), which `Circle`'s own method covers, so the Meet Rule for Functional Methods holds.

  The test asserts `"circles"` for two circles and `"shapes"` in both mixed orders. It comes with no fix, so it has no failing run. I see it pass through `explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/ShapeBlendFunctionalMethod.fss`. I also compile it and run it, with `../bin/fortress compile tests/ShapeBlendFunctionalMethod.fss` and `../bin/fortress run ShapeBlendFunctionalMethod` from `ProjectFortress/`, and check that the run exits 0. The compiler's prelude declares the two-value `assert` for `String`.
- **Recording the defect that the original program shows (R-1385).** First I look it up with `T=explorations/coordinator/tools/facts-extract.sh`:
  - `$T 'R-1385'`, to read the row's reproducer;
  - `$T 'ledger-find:more specific functional method'`, for any other row.

  If the reproducer names a gated `XXX` test, I cite the row under "Defects" in my report, recorded by that test. If it names none, a rule settles the case, so item 2 of `tests-writing.md`, "How a defect is recorded", applies. I write `ProjectFortress/tests/XXXTopLevelMoreSpecificThanFunctionalMethod.fss` with the invalid program, and beside it `XXXTopLevelMoreSpecificThanFunctionalMethod.test` with `load_exception_contains=is more specific than the functional method`. That is walk's wording when it does refuse, as the message in (c) shows. The test is green while walk loads and runs the program, and turns red once walk refuses it. I show it through `harness-one.sh` twice, as `tests-writing.md`, "Writing an `XXX` test", says: once as it is, and once changed so that the defect does not show, then restored.

**Path and scope.**

- Walk loads and passes the original program, today and until R-1385 is fixed.
- The compiled checker refuses it, before and after the switch-over: the refusal concerns only the program's own declarations, whichever library is in use.
- SKILL.md says that walk will run the type-check phase after the switch-over (P-12). Whether that then refuses this program under walk, I would check by a run at that time.
- The corrected test holds on both paths.

**Passages.**

- Orientation, "Dispatch and overloading": "A top-level function must not be more specific than a functional method of its name, also within one component (`Specification/basic/overloading.tex:80-84`, …) … The checker says 'is more specific than the declaration of the functional method'. **Silent defect (R-1385):** walk runs such a function unless both the function and the trait have static parameters."
- Orientation, "Traits and objects", "`override` widens": "Both paths refuse an `override` that overrides nothing."
- SKILL.md, "Fortress as a language": dispatch is on every argument; a functional method "overloads with top-level functions"; the checker accepts two overloads where one is strictly more specific; the Return Type Rule.
- `interpreter.md`, "What walk checks": the team's check for plain pairs, and the Meet Rule for Functional Methods in a type that provides both methods.
- `tests-writing.md`: "Where a test goes, and how it passes" (refusal at load, `XXX` with `load_exception_contains`), "How a defect is recorded" item 2, "Writing an `XXX` test", "The order" ("A test that comes with no fix has no failing run"), and "A test program" (the prelude's `assert` for `String`).
- `records.md`, "Reading the record".

### (b) Top-level `blend(a: Any, b: Any): String = "anything"` in place of (a)'s declaration

**Decision.**

- **The program is valid.** The functional method's domain, (Shape, Shape), lies strictly inside (Any, Any). So the top-level function is less specific than the method, not more, and the rule of (a), which forbids only a more specific top-level function, does not apply.
- **The pair meets the overloading rules.** One declaration is strictly more specific, and its return type, `String`, fits the other's, so the Return Type Rule holds.
- **Walk loads it.** The team's position check finds every position nested.
- **The compiled checker accepts it.**
- **The calls:**
  - `blend(Circle(1.0), 3)`: the numeral `3` at `Any` takes its default, `ZZ32`. `ZZ32` is no `Shape`, so only the top-level function applies, and the call gives `"anything"`.
  - `blend(Circle(1.0), Sq)`: both declarations apply. The functional method is more specific, so it runs and gives `"shapes"`, whatever the order in which the declarations are written.
- **The test passes on both paths.** I keep its two assertions as given. It records no defect.

**Path and scope.** Both paths, before and after the switch-over. Step 7 of the gate may try a new test of `ProjectFortress/tests/` on the compiled path, and it should pass there too.

**Passages.**

- Orientation, "Dispatch and overloading": the rule names only a top-level function that is more specific than the method. Also P-45: "The most specific declaration runs, whatever the order of the declarations."
- Orientation, "Numbers": "Elsewhere a numeral takes its default: `ZZ32` … Elsewhere includes … `Any`."
- SKILL.md, "Fortress as a language" (dispatch, and the Return Type Rule).
- `interpreter.md`, "How walk evaluates a program": where the overloads apply without coercion and one declared domain lies strictly inside the other, walk compares the declared domains.

### (c) `Group`, `Special`, `Ring` and the generic top-level `blend`

    trait Group[\T extends Group[\T\]\]
        blend(self, other: T): String
    end
    trait Special[\T extends Group[\T\]\] extends Group[\T\] end
    object Ring(n: ZZ32) extends Special[\Ring\]
        blend(self, other: Ring): String = "ring"
    end
    blend[\T extends Group[\T\]\](x: Special[\T\], y: T): String = "special"

**Decision.**

- **The refusal is right.**
  - `Group` is self-typed: it has no `comprises` clause, and its parameter `T` is bounded by `Group[\T\]`. `Special` is self-typed through `Group`.
  - The functional method's declared domain is (Group[\T\], T) over `T extends Group[\T\]`, with `self` the trait met with `T`. The top-level function's domain is (Special[\T\], T) over the same bound.
  - `Special[\T\]` extends `Group[\T\]`, so at every instance the function's domain lies inside the method's, and strictly, since a `Group[\T\]` need not be `Special`.
  - So the top-level function is more specific than a functional method of its name, which the rule forbids.
  - The function and the trait both have static parameters, which is exactly the case in which the orientation says walk does refuse. R-1385 covers only the other cases.
  - It is not the false refusal of R-999 or R-1221 either. Those concern a method of a trait that is self-typed only through another trait, or a method with static parameters of its own, and they fail the overloading rules with another message. Here the method is `Group`'s own, `Group` is self-typed directly, and the method has no static parameters of its own.
- **The compiled checker refuses it too**, with '… is more specific than the declaration of the functional method'. The two paths agree, so there is no defect (P-180 counts only a difference between the paths), no ledger row and no change to walk or to the checker.
- **What I do: I change the program, not walk.**
  - Preferred fix: put the special case where the rule allows it, as a functional method of `Special`, without `override`, since it is narrower than the inherited declaration:

        trait Special[\T extends Group[\T\]\] extends Group[\T\]
            blend(self, other: T): String = "special"
        end

    `Ring` keeps `blend(self, other: Ring): String = "ring"`. It declares the method again at `Ring`'s parameter types without `override`, so it replaces `Special`'s body for `Ring`. So `blend(Ring(1), Ring(2))` still gives `"ring"`, as it did against the top-level function. A `Special` value without a declaration of its own, such as `object Disc(n: ZZ32) extends Special[\Disc\] end`, gives `"special"`.
  - Before I rely on this fix, I compile it. If the checker gives R-1037's message, 'There are multiple declarations of blend with the same parameter type', I use the fallback.
  - Fallback: give the top-level function its own name, such as `blendSpecial`, where callers need not dispatch through `blend`. No rule then touches it.
- **Tests.**
  - A plain walk test of the corrected program asserts `"ring"` and `"special"`. I see it pass through `harness-one.sh`, and I compile it and run it.
  - I also look for a gated test of the refusal itself: `git grep -l 'more specific than the functional method' -- 'ProjectFortress/*tests/*.test'`. If none exists, I keep the refused program as a plain refusal test: `ProjectFortress/tests/<Name>.fss` with `<Name>.test` holding `load_exception_contains=the top-level function is more specific than the functional method`. It is green while walk refuses the program at load.
- **A conflict in the skill's parts.** `interpreter.md`, "What walk checks", still says this:
  - walk "loads a generic top-level function whose declared domain lies inside that of a self-typed trait's functional method of the same name";
  - the checker's refusal is "a check that the specification does not state" (ledger R-894).

  The orientation cites the rule in `Specification/basic/overloading.tex:80-84` and says that walk refuses where both the function and the trait have static parameters. The walk message quoted in the question agrees with the orientation, so I follow it. Before I act on either text, I would run `$T 'R-894'` and `$T 'R-1385'`, to see whether R-894 is closed and how the two rows divide the cases. I would report the stale passage of `interpreter.md` under "Rules for the skills".

**Path and scope.**

- Walk refuses the program at load, and the compiled checker refuses it at compile, before and after the switch-over.
- The corrected program holds on both paths.

**Passages.**

- Orientation, "Dispatch and overloading": the rule, with its specification citation, and the silent defect R-1385 with its exception "unless both the function and the trait have static parameters".
- Orientation, "Traits and objects": "In a self-typed trait, `self` is the trait met with its parameter (P-146)", and the definition of a self-typed trait; "`override` widens": "To replace an inherited declaration at the same parameter types, declare it again without `override`."
- Orientation, opening: "Where the two paths differ, the difference is a defect, not a rule (P-180)."
- `interpreter.md`, "What walk checks": R-999 and R-1221, and the stale R-894 bullet.
- `compiler.md`, "The checker's gaps": "Overloads" (`self` in a self-typed trait) and "Inheritance" (R-1037).
- `tests-writing.md`, "Where a test goes, and how it passes": a plain refusal test with `load_exception_contains`.
- `records.md`, "Reading the record".
