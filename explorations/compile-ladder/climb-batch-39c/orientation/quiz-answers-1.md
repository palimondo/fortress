# Quiz answers, reader 1

Cases file: `quiz-cases.txt` lists question 23 only.

Sources I read: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, every area part under `references/` except `revival-changes.md` and `sources.md`, and the orientation (`explorations/compile-ladder/climb-batch-39c/orientation/orientation.md`). I opened nothing else, and ran nothing.

## Question 23

The setting: `trait Shape` with the functional method `blend(self, other: Shape): String = "shapes"`, and the objects `Circle(r: RR64)` and `Sq`, both extending `Shape`.

### Before I act: what I would look up

1. The two ledger rows the passages name, with `T=explorations/coordinator/tools/facts-extract.sh`:
   - `$T 'R-1385'`: its status, which paths it names, and its reproducer cell. If the reproducer is an `XXX` test that already covers a plain top-level function beside a functional method of a trait without static parameters, I add no second test of that case (tests-writing.md, "Names, comments, citations": "Assert each case in one test only").
   - `$T 'R-894'`: its status. interpreter.md, "What walk checks", says walk *loads* "a generic top-level function whose declared domain lies inside that of a self-typed trait's functional method", and calls the checker's refusal "a check that the specification does not state". Two things disagree with that bullet. The orientation cites the rule in the specification (`Specification/basic/overloading.tex:80-84`, `basic/components/source-code.tex:264-265`). And case (c) says walk *refuses* such a function beside the self-typed `Group`. If R-894 is closed, or the cited lines state the rule, the interpreter.md bullet is stale. I would report that under "Rules for the skills" and work from the orientation.
2. `$T 'ledger-find:functional method more specific'`, to find any other row on this rule.
3. `git grep -l 'more specific than the' -- 'ProjectFortress/*tests*'`, to find tests that already pin either message, walk's or the checker's. I add a new case to such a test rather than starting another one (tests-writing.md, "Names, comments, citations").
4. `Specification/basic/overloading.tex:80-84` and `basic/components/source-code.tex:264-265`, read to confirm the rule I cite in the test's comment. I would cite them by section, not by line (tests-writing.md).

### (a) A top-level `blend(a: Circle, b: Circle): String = "circles"`

**Under walk:** the test loads and passes.
- `blend(Circle(1.0), Circle(2.0))` runs the most specific declaration. `(Circle, Circle)` lies strictly inside `(Shape, Shape)`, so it gives `"circles"`.
- `blend(Circle(1.0), Sq)` fits only the functional method, so it gives `"shapes"`.

That walk loads the program is the silent defect R-1385: walk runs a plain top-level function that is more specific than a functional method of its name.

**The program is invalid.** A top-level function must not be more specific than a functional method of its name, even within one component. `(Circle, Circle)` lies inside `(Shape, Shape)`.

**On the compiled path:** the checker refuses it in its overloading check: '… is more specific than the declaration of the functional method'. A walk-only pass therefore proves nothing. If the gate's step 7 tries the file on the compiled path, the compile fails, and the file is only counted as a failure, not added to the list.

**What I write.** I do not keep the test as written: a plain gated test would assert what a defect produces. Instead, I give the circles their answer as a functional method of `Circle`. Its domain `(Circle, Circle)` is strictly inside the trait's domain, so it is a valid overload under the rule "one is strictly more specific". It overrides nothing, so it carries no `override`. Its return type `String` satisfies the Return Type Rule.

`ProjectFortress/tests/FunctionalMethodNarrowerInObject.fss`:

    component FunctionalMethodNarrowerInObject
    export Executable

    (* An object's narrower functional method answers for its own pair; the trait's answers the rest. *)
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
    end

    end

What it asserts: `"circles"` and `"shapes"`. Both hold under walk and on the compiled path; the prelude has the two-value `assert` at `String`.

I run it through the harness after the setup lines:

    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/FunctionalMethodNarrowerInObject.fss

It comes with no fix, so it has no failing run.

**Recording R-1385.** The rule settles the case, so the defect is recorded as tests-writing.md, "How a defect is recorded", item 2: a gated `XXX` test that asserts the rule's answer. I write it only if the lookup in step 1 shows that R-1385 has no reproducer that covers this case.

`tests/XXXTopLevelNarrowerThanFunctionalMethod.fss` contains the trait, `Circle`, the top-level `blend(a: Circle, b: Circle)`, and `run(): () = println("loaded")`. Beside it goes `XXXTopLevelNarrowerThanFunctionalMethod.test` with this line:

    load_exception_contains=the top-level function is more specific than the functional method

That is the fixed part of walk's own message for this rule, which (c) quotes. I match only that text, never the declaration names, because walk names them in an order that varies from run to run.

The test is green while walk loads and runs the program, and turns red once walk refuses it. As the first `XXX` test of the change, I run it twice through `harness-one.sh`, naming the `.fss` and the `.test`:
1. As written: it must report an expected failure.
2. Changed for one run so that walk refuses, then restored: it must report red. To make walk refuse, I make `Shape` and the top-level `blend` generic, the form walk already refuses (case (c)).

The row's note or its reproducer cell then names this test: written with `ledger.py note`, or handed over in my report if my brief does not let me write the ledger.

### (b) A top-level `blend(a: Any, b: Any): String = "anything"` instead

**The program is valid.** The rule forbids a top-level function that is *more* specific than the functional method; this one is less specific.
- `(Shape, Shape)` lies strictly inside `(Any, Any)`, so the pair is ordered.
- The more specific declaration's `String` is a subtype of the other's `String`, so the Return Type Rule holds.

**Paths:** it loads under walk, and the checker accepts it, against the prelude and against the one library. The test passes on both paths:
- `blend(Circle(1.0), 3)` gives `"anything"`. The numeral takes its default `ZZ32` at `Any`, and no coercion carries it to `Shape`, so only the top-level declaration applies.
- `blend(Circle(1.0), Sq)` gives `"shapes"`. Both declarations apply, and the more specific one runs, whatever the order of the declarations.

The test is a plain walk test asserting those two values. Nothing in it touches a compiled-path trap: neither argument is a tuple passed at `Any`, and the prelude has `assert` at `String`.

### (c) The generic `Group` / `Special` / `Ring` program

**Walk's refusal is right.** `Group[\T extends Group[\T\]\]` has no `comprises` clause, and its parameter is bounded by `Group[\T\]`, so it is self-typed. `Special` is self-typed too, through `Group`. In `Group`'s bodies, `self` is `Group[\T\]` met with `T`, and every value of `Group[\T\]` is a `T`.

The top-level declaration's domain is `(Special[\T\], T)`. That lies strictly inside the functional method's domain:
- under the checker's reading of `self` for this rule, `(Group[\T\], T)`;
- under the self-typed reading, `(Group[\T\] ∩ T, T)`.

So the top-level function is more specific than a functional method of its name, which the rule forbids. Walk agrees with the rule here; R-1385 covers only plain functions, and generic ones beside a trait *without* static parameters.

**The compiled checker refuses it as well:** '… is more specific than the declaration of the functional method'. In its overloading check, `self` has the type `Group[\T\]`, and `(Special[\T\], T)` lies inside `(Group[\T\], T)`.

**What I do:**
- I change neither walk nor the checker: the two paths agree with the rule, so there is no defect to record.
- Before relying on the refusal, I find its case in interpreter.md, "What walk checks", and do the R-894 lookup above. The bullet there predicts a load, not a refusal.
- If the program must run, I move the "special" answer off the top level. Either `Special` gets a body for the inherited abstract method, `blend(self, other: T): String = "special"`, which bodies may define (P-147), with `Ring` keeping its own `blend(self, other: Ring)` with no `override`; or I give the top-level function another name. Before choosing the body in `Special`, I read R-1037 (`$T 'R-1037'`): the checker refuses some objects that reach a generic self-typed trait's method through a trait that declares it again. I would run the rewritten program on both paths before keeping it.
- If my test is meant to pin this refusal, it is a plain walk refusal test, unless step 3 of the lookup finds one already: `tests/TopLevelNarrowerThanGenericFunctionalMethod.fss` with a `.test` holding `load_exception_contains=the top-level function is more specific than the functional method`. It is green because walk refuses as named.
- For the compiled side, a compiled test with `compile` and `compile_err_contains=is more specific than the declaration of the functional method`. In the compiled folders, the `XXX` file-name prefix marks a command that must fail, so this test is named `XXX…`.

### Path and scope

- (a): walk loads and passes, the compiled checker refuses. This holds before and after the switch-over, because the rule does not depend on the library.
- (b): valid; loads under walk and compiles on the compiled path, against either library.
- (c): both paths refuse.

### Passages relied on

- `orientation.md`, "Dispatch and overloading":
  - "A top-level function must not be more specific than a functional method of its name, also within one component … The checker says 'is more specific than the declaration of the functional method'. Silent defect (R-1385): walk runs such a plain top-level function, and a generic one beside a functional method of a trait without static parameters."
  - "The most specific declaration runs, whatever the order of the declarations."
- `orientation.md`, opening section: "A path that departs from a rule here has a defect … A program that one path accepts is not proven valid … If walk refuses a program, find the case in `interpreter.md`, 'What walk checks', before you change the program or walk."
- `orientation.md`, "Traits and objects":
  - the self-typed trait (P-146);
  - "`override` widens … To replace one at its own parameter types, declare it again without `override`";
  - "Bodies define an inherited abstract method … (P-147)".
- `orientation.md`, "Numbers": "Elsewhere a numeral takes its default … Elsewhere includes … `Any`".
- `SKILL.md`, "Fortress as a language":
  - "Dispatch is on every argument … The checker accepts two overloads only if … one is strictly more specific";
  - "Functional methods … It overloads with top-level functions."
- `interpreter.md`, "What walk checks":
  - the R-894 bullet: "It loads a generic top-level function whose declared domain lies inside that of a self-typed trait's functional method …";
  - "Walk's overload-ambiguity message names its two declarations in an order that varies from run to run."
- `compiler.md`:
  - "The checker's gaps", "Overloads": `self` has the type `T[\X\]` in the overloading rules, except in the exclusion test;
  - "The checker's time": the overloading check is the second stage;
  - "The checker's gaps", "Inheritance": R-1037.
- `tests-writing.md`:
  - "Where a test goes, and how it passes": `load_exception_contains`, and "An `XXX` test here records a refusal that walk misses";
  - "How a defect is recorded", item 2;
  - "Writing an `XXX` test": the two runs;
  - "Names, comments, citations": "Assert each case in one test only".
- `tests-running.md`, "Interpreter tests": `harness-one.sh`.
- `gate.md`, "The suite on the compiled path": a tried program that fails is only counted.
- `records.md`, "Reading the record": the `R-N` and `ledger-find:` queries.
