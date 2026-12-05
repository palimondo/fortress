# Cold read of fortress-repo, base efc201f29

Parts read, under `.claude/skills/fortress-repo/references/`: `build-and-caches.md`, `compiler.md`, `library.md`, `revival-changes.md`, `tests-writing.md`. Reader: a worker new to the repository. Line numbers are those at HEAD (a81fe0dc4).

## 1. Lint

Command, from `/home/user/fortress`: `python3 explorations/coordinator/tools/skills-lint.py` on the five parts.

Output: none. Exit 0. No lint hits.

## 2. What a worker would do differently, section by section

**build-and-caches.md, "parser directory" (line 13) and "Setting up each call" (line 37).** A run that ends normally deletes its parser directory. A run killed with SIGKILL leaves it, so I still remove `<tree>/tmp/fortress*rats` when no run of mine is live. Limit: the part does not say which of my stops send SIGKILL (the Bash tool's kill at its time limit, an interrupt, a stop of the session's process). Second question: line 37 holds repair history, and repeats line 13.

**compiler.md, "What the compiled path cannot compile yet" (line 78).** I write no trait or object that extends a generic trait at a static argument where a tuple or an arrow type holds another tuple or arrow type. A flat tuple there, with `Any` inside, is no longer a known crash. Limits: "an element of ... an arrow" is not defined, and the sentence gives no form to write instead.

**compiler.md, "Natives" (line 123).** A private method of a helper class may use Java types with no Fortress counterpart. Every other method must map. Limit: the part does not say whether package-private and protected methods count as private.

**compiler.md, "Traps of the compiled path" (bullets deleted at old lines 139, 144 and 161).** I write a `try` or `case` of numerals at an untyped binding, and an atomic expression of a numeral, with no workaround. An object whose value parameters have other names than the api's is now an export-check refusal (`library.md:46`), not a run-time `NoSuchMethodError`. Second question: no history left. But the deletion at old line 161 also took the blank line before "## The checker's gaps", and the skill's only definition of "value parameter".

**library.md, "The curator's decisions on the library" (line 25).** A `SUM` whose instance comes from a declared type that is not a number type also ends empty or filtered in `CastError`, not only one with a written static argument. Limits: the sentence does not name its path (walk), and "a declared type" is wider than the types that walk reads (`revival-changes.md:122`).

**library.md, "Designing a change" (lines 38, 45, 46).** I can match an api's field by a component getter, with a setter where the field is `settable` or `var`, in place of a component field. I give each value parameter the api's name, position, type and modifiers, and the export check refuses a difference. Limits: `settable` and "value parameter" are not defined, and "place" reads as the word's numeral sense.

**revival-changes.md, opening (line 7).** "R-N" is the form of a ledger row's citation. No other change of action.

**revival-changes.md, "Traits and objects" (lines 32, 41, 43).** "Self-typed" now points ahead to its definition. A compiled `typecase` that gives `self` in one arm and another value in the other fails verification. The checker refuses a narrower return type in an object that redeclares an abstract dotted method of a self-typed trait. In two cases, walk's load check refuses a valid pair of a generic function and a functional method of `T`. I avoid the first two forms, but the change dropped the form to write in place of each, so I must search.

**revival-changes.md, "Reductions and comprehensions" (line 128).** As `library.md:25`: under walk, a group instance that is not a number type, written or declared, ends an empty or filtered `SUM` in `CastError`. Limit: the line reads two ways (flag 13).

**revival-changes.md, "Implementation limits" (line 138).** Under walk, `x[:b:c]` takes other elements than the specification's, with no error. I test the specification's answer in an `XXX` test (line 7). Limits: no form to write under walk is given, and the bold rule states a departure, not the rule.

**tests-writing.md, "Where a test goes, and how it passes" (line 45).** A parse error is not a refusal at load, so I do not test one with `load_exception_contains`. Limit: the part does not say what a test of a parse error is instead.

## 3. Flags

### build-and-caches.md

**1. Line 13.** "and deletes it when the JVM exits. A JVM killed with SIGKILL leaves it."
- Kind: a claim that a worker could not check.
- Problem: a worker cannot tell which of its stops send SIGKILL (the Bash tool's kill at its time limit, an interrupt, a stop of the session's process), so it may think that a run it lost left nothing.
- Confidence: low. The cleanup rule at line 39 still covers the case.
- Fix: restate, in the section and not in the glossary (flag 3): "A JVM killed by `kill -9`, by the kernel's out-of-memory killer or [the stops of `session.md` that send SIGKILL] leaves it."

**2. Line 37.** "Hundreds of them once filled the disk allowance, before a run deleted its own."
- Kind: repair history that changes no action. It also reads two ways: "before a run deleted its own" can be the order of events in one incident, or "before the fix that made a run delete its own".
- Problem: a worker reads a past incident and a past fix, and gets no action from them.
- Confidence: high.
- Fix: delete.

**3. Line 37.** "A run killed with SIGKILL still leaves its directory."
- Kind: detail that changes no action: it repeats line 13.
- Problem: one fact stands twice in one part, and the glossary entry at line 13 holds behaviour, not a noun phrase.
- Confidence: medium.
- Fix: cut line 13 to "...gets a Rats! parser generated when it runs, in its JVM's temporary directory." Restate line 37 as: "With the lines above, your runs that import a DSL grammar put their parser directories in `<tree>/tmp/`. A run deletes its own when its JVM exits, but a JVM killed with SIGKILL leaves it. So:"

### compiler.md

**4. Line 78.** "Where an element of a tuple or an arrow there is itself a tuple or an arrow, the code generator crashes (ledger R-1158)."
- Kind: a sentence that reads two ways.
- Problem: "an element of an arrow" is not defined (its parameter types, its result type, or both). "There" leans on "compiles with `Any` as the static argument", which reads as "a written `Any` compiles" or as "every static argument compiles as `Any`". The sentence gives no form to write instead.
- Confidence: medium.
- Fix: restate: "Where that static argument is a tuple or an arrow type, and one of its element types, parameter types or result type is itself a tuple or an arrow type, as `Gen[\(ZZ32, (ZZ32, ZZ32))\]` or `Gen[\(ZZ32 -> ZZ32) -> ZZ32\]`, the code generator crashes (ledger R-1158)." Add the form to write instead, if one is known.

**5. Line 123.** "The wrapper generator wraps every method of a class that it is given, except the private methods. ... So give every method of a helper class, except a private one, a signature that maps to Fortress."
- Kind: a sentence that reads two ways.
- Problem: a Java worker can read "private" as the `private` modifier only, or as every method that is not public. It may then give a package-private or protected method a type with no Fortress counterpart, and fail the whole import.
- Confidence: medium.
- Fix: name the access levels, as the code has them: "The wrapper generator wraps every method of a class that it is given, except a method declared `private`. It wraps package-private and protected methods too." Or "It wraps only the public methods", whichever holds.

**6. Lines 158 and 159.** The deletion of the bullet at old line 161 also took the blank line before "## The checker's gaps".
- Kind: a break of the part's register (its layout: every other heading has a blank line before it).
- Problem: some Markdown renderers join the heading to the list item above it. No worker acts wrongly.
- Confidence: low.
- Fix: put back the blank line.

### library.md

**7. Line 38, and line 46.** "Give an object's value parameters the api's names, because they are its fields".
- Kind: a term not defined where it is used. The change made it so: the deleted bullet at `compiler.md` old line 161 held the skill's only definition, "A value parameter is a parameter of an object's constructor, and also a field."
- Problem: a Java or Scala worker can read "value parameter" as any parameter that is not static, a function's too. The term is still used at `compiler.md:131` and `:172` and at `interpreter.md:29`.
- Confidence: high.
- Fix: define it at its first use here: "An object's value parameters, as `z` in `object Np(z: ZZ32)`, are the parameters of its constructor, and also its fields. Give them the api's names (the export check, below)."

**8. Line 25.** "With a static argument written, or a declared type, that is not a number type, such as a user group, an empty or filtered `SUM` ends in `CastError` (ledger R-436)."
- Kind: a sentence that reads two ways.
- Problem: "a declared type" reads as any declared type, a field's too, while walk reads only a local variable's type or a top-level or local function's return type (`revival-changes.md:122`). The sentence also does not say that it holds under walk.
- Confidence: low.
- Fix: restate: "Under walk, where the static argument, written or taken from the declared type that walk reads, is not a number type, as a program's own group, an empty or filtered `SUM` ends in `CastError` (ledger R-436)."

**9. Line 45.** "with a setter of its name where the field is `settable` or `var`."
- Kind: a term not defined where it is used.
- Problem: a worker knows no Fortress field modifiers. `settable` is defined nowhere in the skill. `hidden`, in the same sentence, is explained only two lines later, and in part ("A `hidden` field has no getter").
- Confidence: medium.
- Fix: define both at this line, as the specification has them: "Unless the field is `hidden`, the modifier that gives it no getter, a component getter of its name and type matches it too, with a setter of its name where the field is `var` or `settable`, the modifier that gives it a setter."

**10. Line 46.** "by its name, its place, its type and its modifiers other than `var`."
- Kind: a sentence that reads two ways.
- Problem: elsewhere the skill uses "place" for a site in the program that fixes a numeral's type (`revival-changes.md`, "Numbers"; `compiler.md:137`), so a worker can read "its place" as a site, not as the position in the parameter list.
- Confidence: low.
- Fix: restate: "by its name, its position in the parameter list, its type and its modifiers other than `var`."

### revival-changes.md

**11. Line 41.** "One shape of a compiled body that returns `self` at `X` fails the JVM's verification when its class loads: a `typecase` that gives `self` in one arm and another value in the other (R-1070)."
- Kind: a gotcha that the passage leaves out.
- Problem: the change dropped the form to write in that arm ("bind `self` at the returned type, as `do r: X = self; r end`"). A worker who meets the `VerifyError` has no action, and must search the ledger.
- Confidence: medium.
- Fix: add the action that holds, for example: "In that arm, bind `self` at the returned type, as `do r: X = self; r end`." If no form works, say: "Write no such `typecase` in a compiled body."

**12. Line 43.** "So it refuses a narrower return type in the object, which the rule accepts and walk runs."
- Kind: a gotcha that the passage leaves out.
- Problem: the change dropped the form to write ("Declare the object's method at `T`'s return type ...", and the pair of getters). `compiler.md:162` sends the worker here for this case, so a worker who meets the refusal finds no action in either part.
- Confidence: medium.
- Fix: add the action that holds, for example: "Declare the object's method at `T`'s return type, with the object's type for `X`."

**13. Line 128.** "at a group that is not a number type, written or declared, an empty or filtered `SUM` ends in `CastError` (R-436)."
- Kind: a sentence that reads two ways.
- Problem: "written or declared" can modify the static argument, or "a group" (a group that the program writes or declares itself). "Group" is not named as a type that extends `AdditiveGroup`, and "filtered" is not defined.
- Confidence: medium.
- Fix: restate: "where the static argument, written or taken from the declared type, is not a number type, as a program's own `AdditiveGroup`, an empty `SUM`, or one with a filter, as `SUM[\G\][j <- 0#n, j > 2] f(j)`, ends in `CastError` (R-436)."

**14. Line 138.** "**An implicit strided subscript `[:b:c]` takes the wrong elements under walk, with no error (R-609).**"
- Kind: a sentence that breaks the part's register.
- Problem: line 5 says that each bold rule states the rule of this tree, and line 7 says that a sentence that cites a row states a behaviour that is not settled. This bold sentence states walk's departure and cites a row, so a worker cannot tell the rule from the departure by the bold.
- Confidence: medium.
- Fix: restate: "**An implicit strided subscript `[:b:c]`, with no left end written, counts from the left end of the subscripted axis, as `l:b:c`.** So `"abcdef"[:3:2]` is `"ac"`. On an array, a list or a string, the interpreter's library counts back from `b` in steps of `c` instead, with no error, so under walk it is `"bd"` (R-609)."

**15. Line 138.** The paragraph as a whole.
- Kind: a gotcha that the passage leaves out.
- Problem: a worker who writes `s[:b:c]` in a program under walk gets the wrong elements with no error, and the passage gives no form to write instead.
- Confidence: medium.
- Fix: add the form that holds, for example: "Under walk, write the left end, as `s[0:3:2]`." If the explicit form is wrong too, say so.

### tests-writing.md

**16. Line 45.** "or a static error of a phase after the parse and before the run, such as the disambiguator's, counts as a refusal."
- Kind: a gotcha that the passage leaves out.
- Problem: the change takes the parse's errors out of the refusals at load, but does not say what a `load_exception_contains` test of a parse error reports, or where a test of one goes. A worker who must test a syntax refusal under walk searches.
- Confidence: low.
- Fix: add one sentence, as the harness behaves, for example: "A parse error is not a refusal at load: test it in `parser_tests/` (below)." Or say what the harness reports for it.

## 4. Undefined terms

- value parameter: `library.md:38`. Its only definition went with `compiler.md` old line 161. It is also used at `compiler.md:131`, `:172` and `interpreter.md:29`.
- `settable`: `library.md:45`.
- `hidden`: `library.md:45`. Explained in part at `:47`, after its use.
- element of an arrow: `compiler.md:78`.
- place, of a value parameter: `library.md:46`. Elsewhere "place" is a site that fixes a numeral's type.
- group, as a type: `revival-changes.md:128`.
- filtered `SUM`: `revival-changes.md:128`. Also at `library.md:25`, outside the change.
- implicit strided subscript: `revival-changes.md:138`. The form `[:b:c]` shows it, so low.

## 5. Gotchas

- A worker whose run the Bash tool killed at its limit, or a stop ended, takes "deletes it when the JVM exits" to mean that nothing is left, and does not clean up: `build-and-caches.md:13`, `:37`.
- A worker writes a static argument such as `(ZZ32, ZZ32 -> ZZ32)` in an `extends` clause, and cannot tell whether an arrow inside a tuple crashes the code generator: `compiler.md:78`.
- A worker gives a package-private or protected helper method a type with no Fortress counterpart, and the whole import fails: `compiler.md:123`.
- A worker cannot tell which parameters are value parameters, does not match an object's constructor parameters to the api's names and positions, and the export check refuses the component: `library.md:38`, `:46`.
- A worker reads "a declared type" as a field's or a method's return type, and expects `CastError` where walk does not read the type: `library.md:25`.
- A worker meets the `VerifyError` of a compiled `typecase` that gives `self` in one arm, and finds no form to write: `revival-changes.md:41`.
- A worker meets the checker's refusal of a narrower return type in an object, follows `compiler.md:162` to `revival-changes.md:43`, and finds no form to write.
- A worker writes `s[:b:c]` under walk, and gets the wrong elements with no error: `revival-changes.md:138`.
- A worker writes a `load_exception_contains` test of a parse error, and finds no place for it: `tests-writing.md:45`.

## 6. Count

16 flags: 2 high, 9 medium, 5 low. Lint hits: 0.
