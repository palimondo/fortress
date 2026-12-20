# Cold read of fortress-repo, base 9c5a6309c

I read the skill as a worker new to the repository. The parts that I judged: `SKILL.md`, `compiler.md`, `gate.md`, `interpreter.md`, `library.md`, `revival-changes.md`, `tests-running.md` and `tests-writing.md`. `references/sources.md` also changed since the base. The task does not name it, and `SKILL.md` says that it serves only to maintain the skill, so I did not judge it.

## 1. The lint

The command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since 9c5a6309c \
        .claude/skills/fortress-repo/SKILL.md .claude/skills/fortress-repo/references/compiler.md \
        .claude/skills/fortress-repo/references/gate.md .claude/skills/fortress-repo/references/interpreter.md \
        .claude/skills/fortress-repo/references/library.md .claude/skills/fortress-repo/references/revival-changes.md \
        .claude/skills/fortress-repo/references/tests-running.md .claude/skills/fortress-repo/references/tests-writing.md

Its output: nothing. Its exit code: 0. The lint has no hits.

## 2. What I would do differently, section by section

- `SKILL.md`, "Fortress as a language", "Functional methods": I would not give one type a dotted and a functional method of one name. I would expect both paths to load such a pair where one declaration holds both. I could not tell whether that load is allowed or a defect (flag 1).
- `SKILL.md`, "Numbers are siblings, not a tower": I would treat `ZZ8`, `ZZ16`, `NN8` and `NN16` as siblings of the other number types, none a subtype of another.
- `compiler.md`, "Natives", the transfer helpers: I would expect the checker to accept a binding over `NN32`, `Char`, `ZZ8`, `ZZ16`, `NN8`, `NN16` or `NN64` whatever helper it names. I would test a moved binding over `NN32` or `NN64` at the values given. For the 8- and 16-bit types, I would not know which values to test (flag 3).
- `compiler.md`, "The checker's gaps", "Overloads": I would expect the checker to refuse an ambiguous dotted call, 'Ambiguous method invocation', unless an `override` takes part. I could not tell which method then runs (flag 4).
- `compiler.md`, "The checker's gaps", "Sizes": I would expect the checker to check a size condition at a type's use, a coercion and a call, with written or inferred static arguments, and to refuse `g[\1\]()`. I could not tell whether a constructor call with inferred static arguments is a call or a type's use (flag 6).
- `compiler.md`, "The checker's time": I would wait up to 240 s for the count stage, in the background.
- `gate.md`, "The suite on the compiled path": I would wait up to 65 minutes for step 7.
- `interpreter.md`, "What walk checks", the disambiguator paragraph: I would expect both paths to refuse a type whose functional and dotted method of one name come from two declarations, and to load the pair where one declaration holds both. I would test the refusal with `load_exception_contains`, because `tests-writing.md` counts a disambiguator error as a refusal at load.
- `interpreter.md`, "What walk checks", the first item: I would expect walk to accept two unordered declarations where more specific declarations cover their overlap. I would expect walk to check the dotted methods of a trait without static parameters by the three rules. I could not tell which check and which message walk gives for two top-level functions of one and of two parameters (flag 11), nor what "types the type's own methods" changes (flag 10).
- `interpreter.md`, "What walk checks", the departures: I would expect walk to check a generic object's own dotted methods without static parameters at load, once for every instance.
- `interpreter.md`, "Natives": I would carry `ZZ8`, `ZZ16`, `NN8` and `NN16` in a helper's `int`.
- `library.md`, "The curator's decisions on the library": I would write `x.asRR64` to turn an 8- or 16-bit integer into a float, a checked getter such as `x.asZZ8` between integer types, and a `bitsAs` getter to keep low bits. I could not tell which `bitsAs` getters exist (flag 15).
- `library.md`, "Designing a change", the type aliases: I would copy an api's alias into the component as written, and not replace a named alias with the type that it stands for.
- `revival-changes.md`, the opening: I would read a sentence with a P-N as a decision of the curator, and one without as a fact of the tree. No change of action.
- `revival-changes.md`, "Dispatch and overloading", the silent defects: I would test walk's refusal of an operator that overlaps the library's with an empty cache.
- `revival-changes.md`, "Traits and objects": no change of action. The reworded sentences on R-416 and on `Index` read more plainly.
- `revival-changes.md`, "Static parameters, `where` clauses and sizes": I would expect sizes to compare after numeral arithmetic. I would expect the checker to check a size condition only at a call, and walk at an instance. `compiler.md` says that the checker also checks at a type's use and at a coercion (flag 22).
- `revival-changes.md`, "Numbers": I would use no built-in number type but `QQ` as a parent. In a numeral coercion's body, I would expect a static argument to be a `ZZ` where nothing fixes its type. I would expect a folded quotient that is not whole to be a `QQ`, or an `RR64` where a numeral has a radix point. I would read `powerCount32` for the form of a power over `AnyIntegral`.
- `tests-running.md`, "The two suites": I would wait up to 32 minutes for `ant testFast`.
- `tests-writing.md`, "Writing an `XXX` test": I would copy the run-time pair `XXXOverloadedFnValueCaptured.test` and `OverloadedFnValueCapturedLink.test`.

The second question finds two passages. "still" in `SKILL.md`:132 is repair history (flag 1). "fourteen" in `compiler.md`:133 changes no action (flag 2). The changed text names no record file, batch, rung or review as the source of a rule. It cites only ledger rows and POSITIONS entries, which `revival-changes.md` defines.

## 3. The flags

### SKILL.md

**Flag 1. SKILL.md:132**
- Passage: "Both paths still load such a pair that one body declares (ledger R-1516)."
- Kind: a term not defined ("body"); a sentence that reads two ways ("still"); repair history ("still").
- Problem: elsewhere the skill uses "body" for a method's body ("Bodies define an inherited abstract method"), and "still" reads as "against the rule, a defect" or as "as before, allowed", so a worker cannot tell whether it may write such a pair in one trait.
- Confidence: high.
- Fix: restate: "Both paths load such a pair when one trait or object declares both methods. That is a defect (ledger R-1516), so do not write such a pair."

### compiler.md

**Flag 2. compiler.md:133**
- Passage: "The checker reads `int` as `NN32`, `Char` or an 8- or 16-bit integer type, and `long` as `NN64`, only through fourteen transfer helpers."
- Kind: detail that changes no action.
- Problem: the count "fourteen" changes no action, and the later "one of these seven types" makes the worker count types that this sentence does not name.
- Confidence: low.
- Fix: restate: "The checker reads `int` as `NN32`, `Char`, `ZZ8`, `ZZ16`, `NN8` or `NN16`, and `long` as `NN64`, only through transfer helpers."

**Flag 3. compiler.md:133**
- Passage: "test it on both paths at values where a signed and an unsigned reading differ (2^31 and above for `NN32`, 2^63 and above for `NN64`)"
- Kind: a gotcha that the passage leaves out.
- Problem: the change extends the transfer helpers to `ZZ8`, `ZZ16`, `NN8` and `NN16`, but a worker who moves a binding over one of them gets no values to test, and may test at small values where a wrong helper passes.
- Confidence: medium.
- Fix: restate with values for each of the seven types, as "(2^7 and above for `NN8`, 2^15 and above for `NN16`, 2^31 and above for `NN32`, 2^63 and above for `NN64`, and negative values for `ZZ8` and `ZZ16`)". The writer confirms the values for the signed types and for `Char`.

**Flag 4. compiler.md:173**
- Passage: "At a dotted call that several methods fit and none is most specific, an `override` decides the call. Otherwise the checker refuses it: 'Ambiguous method invocation'."
- Kind: a sentence that reads two ways; register (a thing as the subject of a verb of judgement).
- Problem: a worker cannot tell which method runs, the one declared with `override` or the one that it overrides, nor whether walk chooses the same one.
- Confidence: medium.
- Fix: restate: "At a dotted call that several methods fit, where none is the most specific, the checker chooses the method declared with `override`. Where none of them is declared with `override`, it refuses the call: 'Ambiguous method invocation'." Add what walk does at such a call.

**Flag 5. compiler.md:193**
- Passage: "A call can infer or write its static arguments."
- Kind: register (a thing as the subject of verbs of agency).
- Problem: a call neither infers nor writes, so the worker must guess that the sentence means that the check holds in both cases.
- Confidence: low.
- Fix: restate: "At a call, the checker checks the condition whether the static arguments are inferred or written."

**Flag 6. compiler.md:193**
- Passage: "A constructor's written call counts as its type's use."
- Kind: a sentence that reads two ways.
- Problem: "written call" reads as any constructor call in the source, or as one whose static arguments are written, and the case of inferred static arguments stays open, so a worker cannot tell whether an open condition there passes unchecked or needs an enclosing `where` clause.
- Confidence: medium.
- Fix: restate: "A constructor call whose static arguments are written, as `Word[\9\](0)`, is a use of its type. A constructor call whose static arguments are inferred is a call." The writer confirms the second sentence.

### gate.md

**Flag 7. gate.md:74**
- Passage: "It takes about 30 to 65 minutes, by the machine."
- Kind: register (a coined phrase).
- Problem: "by the machine" reads as "measured by the machine" as well as "depending on the machine".
- Confidence: low.
- Fix: restate: "It takes about 30 to 65 minutes, depending on the machine."

### interpreter.md

**Flag 8. interpreter.md:73**
- Passage: "On both paths, it refuses a type with a functional and a dotted method of one name from different bodies, one of them inherited. ... A pair that one body declares loads (ledger R-1516)."
- Kind: a term not defined ("body"); a sentence that reads two ways.
- Problem: the part does not say that a "body" is a type's declaration; "one of them inherited" reads as "exactly one inherited" or as "at least one inherited"; and the last sentence does not say whether the load is a defect, so a worker may write such a pair, or test it as valid.
- Confidence: medium.
- Fix: restate: "On both paths, it refuses a type that has a functional and a dotted method of one name from two declarations: the type's own and a supertype's, or two supertypes'. ... Where one trait or object declares both methods, both paths load it. That is a defect (ledger R-1516)." The writer confirms the case of two supertypes. State the load once: `SKILL.md`:132 states it too.

**Flag 9. interpreter.md:77**
- Passage: "It accepts them if declarations below both cover the overlap, with `comprises` clauses read. A generic declaration without a `where` clause covers by its bounds."
- Kind: a sentence that reads two ways; register (a coined phrase, "covers by its bounds").
- Problem: "below both" reads as "later in the source text" or as "more specific than both", and "covers by its bounds" does not say what the declaration covers.
- Confidence: low.
- Fix: restate: "It accepts them if declarations more specific than both together cover the overlap, with `comprises` clauses read. A generic declaration without a `where` clause covers every type within its bounds."

**Flag 10. interpreter.md:77**
- Passage: "It types the type's own methods from the declarations that they implement."
- Kind: a sentence that reads two ways.
- Problem: a worker cannot tell what walk types (an untyped parameter, every parameter, or the return type), nor how that changes the result of the check.
- Confidence: medium.
- Fix: restate what walk types, as: "In this check, walk gives each parameter without a declared type, of the type's own method, the parameter type of the abstract declaration that the method implements." The writer confirms the meaning.

**Flag 11. interpreter.md:79**
- Passage: "Walk reads two other pairs of lists of different lengths as a call reads them. One is two top-level functions without static parameters, of one parameter and of more. An example is `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`."
- Kind: a term not defined ("as a call reads them"); a sentence that reads two ways.
- Problem: the passage stands in the list of pairs for which walk keeps the team's check and messages, but says that walk reads these pairs another way, and it does not say whether walk loads or refuses the example, or with which message, so a worker cannot write the test.
- Confidence: high.
- Fix: move it out of that list, and restate: "Walk checks two more pairs of lists of different lengths by the three rules. It reads the one parameter as the tuple of the other's parameters, as a call passes a tuple to one parameter. One pair is two top-level functions without static parameters, one with one parameter and one with more. The other is two dotted methods of a generic object. So walk refuses `f(x: Any): String` beside `f(a: ZZ32, b: ZZ32): ZZ32`: "fails the Return Type Rule"." The writer confirms the outcome and the message.

**Flag 12. interpreter.md:79**
- Passage: "The other is a generic object's own dotted methods (below)."
- Kind: a passage that makes the worker search.
- Problem: the case that "(below)" points at, line 88, speaks of the stand-in and not of lists of different lengths, so the worker finds nothing that explains this pair.
- Confidence: medium.
- Fix: delete "(below)", and state the pair as flag 11 does.

**Flag 13. interpreter.md:80 (unchanged text that the change makes wrong)**
- Passage: "a pair that is none of these: two generic declarations, a generic one beside a declaration without static parameters, two dotted methods of an object;"
- Kind: a gotcha.
- Problem: line 77 now checks two dotted methods of a trait without static parameters by the three rules, and line 79 two top-level functions of different lengths, but this item still sends both kinds to the team's check and messages, so a worker expects the wrong message.
- Confidence: medium.
- Fix: restate: "a pair that is none of these: two generic declarations, a generic one beside a declaration without static parameters, two dotted methods of an object or of a trait without static parameters, or a pair of the two kinds above;"

### library.md

**Flag 14. library.md:26**
- Passage: "The checked getters, as `x.asZZ8`, run among all nine integer types."
- Kind: a sentence that reads two ways; register (a coined phrase, "run among").
- Problem: it reads as "each integer type has a getter into each other one", or as "the getters exist on the nine types", with their targets left unsaid.
- Confidence: medium.
- Fix: restate: "Each of the nine integer types has a checked getter into each other one, as `x.asZZ8`."

**Flag 15. library.md:26**
- Passage: "The four have no low-bits function, so write a `bitsAs` getter, as `x.bitsAsNN8` for a `ZZ8`."
- Kind: a term not defined; a gotcha.
- Problem: the passage does not say which `bitsAs` getters exist, so a worker who must keep the low 8 bits of a `ZZ32` cannot tell whether `x.bitsAsZZ8` exists, or only the getter between two types of one width.
- Confidence: high.
- Fix: define it: "A `bitsAs` getter keeps the low bits, as a low-bits function does: `x.bitsAsT` gives the value of type `T` that has the low bits of `x`." Then say from which types to which types it exists.

**Flag 16. library.md:26**
- Passage: "At them, `array1` and `array2` give a plain array, not a `Vector`."
- Kind: a sentence that reads two ways.
- Problem: "them" stands far from its noun, and at other types `array2` gives a `Matrix`, not a `Vector`, as the next bullet says.
- Confidence: low.
- Fix: restate: "At these element types, the factories `array1` and `array2` give a plain array, not a `Vector` or a `Matrix`."

**Flag 17. library.md:61**
- Passage: "They compare the two declarations as written, by their text."
- Kind: a sentence that reads two ways.
- Problem: "by their text" reads as a comparison of the raw text, spaces and comments included, or as a comparison of the types before expansion, so a worker cannot tell whether a change of spacing breaks the match.
- Confidence: low.
- Fix: restate: "They compare the two declarations as written, without expanding a type alias in them." If spacing counts, say so.

### revival-changes.md

**Flag 18. revival-changes.md:3**
- Passage: "A POSITIONS entry (P-N) names the decision of the curator that sets a rule."
- Kind: register (a thing as the subject of a verb of agency).
- Problem: the brief's example "the rule names" has this form, and the sentence no longer says plainly that a sentence with a P-N states a decision.
- Confidence: low.
- Fix: restate: "Where a sentence gives a POSITIONS entry (P-N), the curator decided its rule in that entry."

**Flag 19. revival-changes.md:32**
- Passage: "Test such a refusal with an empty cache (`interpreter.md`, "What walk checks")."
- Kind: a passage that makes the worker search.
- Problem: the pointer names a long section, and the way to run with an empty cache is in one of its last paragraphs.
- Confidence: low.
- Fix: restate: "Test such a refusal with an empty cache, as `COLD_CACHE=1` gives `harness-one.sh` (`tests-running.md`, "Interpreter tests")."

**Flag 20. revival-changes.md:64**
- Passage: "with `g(x)` at its own type"
- Kind: a sentence that reads two ways.
- Problem: "its own type" reads as the declared return type of `g` or as the type that the call gets with no expected type.
- Confidence: low.
- Fix: restate: "Suppose that no declaration of `f` applies to `f(g(x))` with `g(x)` at the type that it has without an expected type."

**Flag 21. revival-changes.md:66**
- Passage: "Sizes are compared by their written form, with numerals multiplied out (P-55)"
- Kind: two words for one thing (`compiler.md`:193 says "after numeral arithmetic"); a sentence that reads two ways.
- Problem: "multiplied out" suggests that only products are computed, so a worker cannot tell whether `2 + 1` equals `3`.
- Confidence: low.
- Fix: restate: "Sizes are compared by their written form after numeral arithmetic (P-55):"

**Flag 22. revival-changes.md:73**
- Passage: "The checker checks it at the call, and walk at each instance."
- Kind: a sentence that reads two ways; a gotcha.
- Problem: `compiler.md`:193 says that the checker checks a size condition at a type's use, a coercion and a call, and the class loader at an instance, but this sentence names only "the call", which a type's condition does not have, and "instance" reads as an object or as an instantiation of a generic function.
- Confidence: high.
- Fix: restate: "The checker checks it at a type's use, a coercion and a call. The class loader and walk check it when they make an instance of a type (`compiler.md`, "The checker's gaps", "Sizes:")." Add when walk checks a generic function's size condition.

**Flag 23. revival-changes.md:93**
- Passage: "In the body, each converts where a type fixes it, not as the `ZZ32` of a plain `nat` parameter."
- Kind: a sentence that reads two ways.
- Problem: the worker cannot tell into what type, or by which rule, a static argument converts.
- Confidence: low.
- Fix: restate: "In the body, each converts as a numeral does at a place that fixes a type, not as the `ZZ32` of a plain `nat` parameter."

**Flag 24. revival-changes.md:95**
- Passage: "A quotient that is not whole defaults to `QQ`, or to `RR64` with a radix point."
- Kind: a sentence that reads two ways.
- Problem: "with a radix point" does not say what has the point: an operand, any numeral of the expression, or the result.
- Confidence: medium.
- Fix: restate: "A quotient that is not whole defaults to `QQ`, or to `RR64` where a numeral of the expression has a radix point."

**Flag 25. revival-changes.md:103 (unchanged text that the change makes incomplete)**
- Passage: "The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`, written `x.asZZ32`, keep the value or raise `IntegerOverflow`."
- Kind: a gotcha.
- Problem: the change adds `ZZ8`, `ZZ16`, `NN8` and `NN16` (`SKILL.md`:135, `library.md`:26), but this rule, which every worker reads whole, lists neither their getters nor that they have no low-bits function, so a worker calls `narrow` or `widen` on them.
- Confidence: medium.
- Fix: add after the list: "The 8- and 16-bit types have checked getters too, as `x.asZZ8`, but no low-bits function: use a `bitsAs` getter (`library.md`)."

### tests-running.md

**Flag 26. tests-running.md:14**
- Passage: "in about 13 to 32 minutes, by the machine"
- Kind: register (a coined phrase).
- Problem: as in flag 7, "by the machine" reads as "measured by the machine" as well as "depending on the machine".
- Confidence: low.
- Fix: restate: "in about 13 to 32 minutes, depending on the machine".

### tests-writing.md

No flag. The change replaces one example pair with another.

## 4. The undefined terms

- "body", for a type's declaration: `SKILL.md`:132, and `interpreter.md`:73.
- "as a call reads them": `interpreter.md`:79.
- "`bitsAs` getter": `library.md`:26.
- "covers by its bounds": `interpreter.md`:77.
- "a constructor's written call": `compiler.md`:193.
- "instance", as the place where walk checks a size condition: `revival-changes.md`:73.

## 5. The gotchas

- A worker writes a dotted and a functional method of one name in one trait, because both paths load the pair and no part says that the load is a defect: `SKILL.md`:132, `interpreter.md`:73.
- A worker moves a binding over `NN8`, `NN16`, `ZZ8` or `ZZ16` onto a signed helper and tests it at small values, where a wrong helper passes: `compiler.md`:133.
- A worker writes a walk test of two top-level functions of one and of two parameters, and expects the team's message or no refusal: `interpreter.md`:79-80.
- A worker expects the team's check and message for two dotted methods of a trait without static parameters: `interpreter.md`:80.
- A worker tests a type's size condition only at a call, and expects the checker to pass the type's use: `revival-changes.md`:73.
- A worker calls `narrow` or `widen` on an 8- or 16-bit integer, or does not look for `asZZ8`: `revival-changes.md`:103.
- A worker cannot find the `bitsAs` getter for the truncation that it needs, or writes one that does not exist: `library.md`:26.

## 6. The count

Flags: 26. High: 4. Medium: 10. Low: 12. Lint hits: 0.
