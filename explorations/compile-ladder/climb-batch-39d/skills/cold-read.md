# Cold read: fortress-repo, climb batch 39d

The skill: `fortress-repo`, read as a worker new to the repository. The base: `f29a4c391`. The changed parts: `references/compiler.md`, `references/interpreter.md` and `references/revival-changes.md`. I read `SKILL.md` whole, the diff of each part, and each part whole.

## 1. The lint

The command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since f29a4c391 .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/revival-changes.md

Its output, whole (exit 1):

    .claude/skills/fortress-repo/references/revival-changes.md:122: register: long25: [26 words] Under walk, a trait's such method keeps `Any`, so an object below it is refused at load, 'does not define an abstract method declared in type'.

## 2. What I would do differently, section by section

compiler.md, "What the compiled path cannot compile yet" (lines 51-55). The code generator has no case for `spawn`, an object expression or an array literal. The part no longer lists a built-in number type named as a value. So I would name one in a compiled test, as `x: Object = ZZ32`.

compiler.md, "Traps of the compiled path", line 147. Nothing. The bullet only says what `forbid` means. Without the `finally` text, it names no trap and no action (flag 1). From the deletion alone, I infer that a compiled `finally` now runs after an exception or an `exit`.

compiler.md, line 148. I would expect a call's arguments to run as tasks only where two or more of them are calls of functions that run a loop, a reduction or a comprehension, directly or through another such function of the same component. I would not rely on the order of arguments. I could not find the limits: a recursive call, a dotted method call, a call into another component (flags 2 and 3). The same answer decides line 149's "unless the arguments fork".

compiler.md, line 151 (a bullet removed). From the deletion alone, I infer that the compiled path and walk now agree on an `exit` after its `label` block has completed.

compiler.md, line 154. I would give each element of a `typecase` tuple pattern a binder and a type. I would expect both paths to refuse `(x, ZZ32)` with 'x is undefined.'. I would expect `(x, k: ZZ32)` to pass the checker and then stop the code generator and walk. The bullet names the same `x` in two ways (flag 4). Its 'x is undefined.' sentence also repeats `revival-changes.md:84`, which every worker on the tree reads first.

compiler.md, "The checker's gaps", line 183. I would not assume the condition of a conditional extension when I give an object's value parameters their types. I could not tell whether a value parameter, which is a field, counts as a member (flags 5 and 6).

interpreter.md, "How walk evaluates a program", line 35. Under walk too, I would write a `Boolean` condition in an `if`. I would test a `Maybe` another way. I could not write that way without a search: the part does not explain `if r <- m` or `m.holds` (flags 7 and 8).

revival-changes.md, "Numbers", line 84. I would type each element of a tuple arm as `name: Type`. At first I read "Bind an element" as one element (flags 9 and 10).

revival-changes.md, "Numbers", line 100. I would compare a candidate's parameter types with those of the declaration that fits the numeral's default type. The change makes the rule clearer. No flag.

revival-changes.md, "Reductions and comprehensions", line 118. I would no longer expect walk to refuse a reduction object whose `simpleJoin` has untyped parameters. Line 122 gives the reason: an object's method takes the abstract declaration's types. No flag.

revival-changes.md, "Implementation limits", line 122. I would write every parameter type. If walk refuses an object at load with 'does not define an abstract method declared in type', I would look for an untyped parameter in a method of a trait above it. For an object expression, I could not tell which path has the defect (flag 14).

Repair history: the changed text holds none. The one passage that the second question finds is the `forbid` bullet, which lost its trap (flag 1).

## 3. Flags

### compiler.md

**Flag 1.** compiler.md:147.
- Passage: "A `try`'s `forbid` clause lists exception types: an exception of a listed type that no `catch` clause took is wrapped in a `ForbiddenException`, which the `try` throws."
- Kind: detail that changes no action (second question); a sentence that reads two ways.
- Problem: the deletion left only the definition that served the `finally` trap, so under "Traps of the compiled path" a worker reads it as a compiled-only behaviour and searches for the difference from walk.
- Confidence: high.
- Fix: delete. If the compiled path differs from walk here, state the difference and what to write instead.

**Flag 2.** compiler.md:148.
- Passage: "fork where two or more of them are calls of functions that do work."
- Kind: register (a coined phrase in place of a plain one).
- Problem: "functions that do work" means nothing until the next sentence, and a worker can first read it as functions with side effects or slow functions.
- Confidence: medium.
- Fix: put the condition in place of the phrase, as in flag 3.

**Flag 3.** compiler.md:148.
- Passage: "Such a function runs a `while` or `for` loop, a reduction or a comprehension, or calls such a function of its component."
- Kind: a sentence that reads two ways.
- Problem: a worker cannot tell whether "runs" means what the body holds or what this call does, whether "its component" is the caller's or the called function's, whether a recursive function without a loop counts (as in `fib(n - 1) + fib(n - 2)`), or whether a dotted method call or an operator application counts as a call, so it cannot write a test of parallel arguments or judge line 149's "unless the arguments fork".
- Confidence: medium.
- Fix: restate: "A call's arguments and an operator's operands fork where two or more of them are calls, written `f(x)`, of functions whose bodies hold a `while` or `for` loop, a reduction, a comprehension, or a call of another such function of the same component." Then add one sentence that says whether a recursive call alone makes such a function. Drop "written `f(x)`" if a dotted call counts.

**Flag 4.** compiler.md:154.
- Passage: "A `typecase` tuple pattern that mixes an untyped and a typed binder, as `(x, y: ZZ32)` [...] Both paths refuse a bare name that names no type, as `x` in `(x, ZZ32)`: 'x is undefined.' Beside an element written as `name: Type`, as in `(x, k: ZZ32)`, the checker accepts such a name, and the stops above follow (ledger R-1418)."
- Kind: register (one word for one thing); a sentence that reads two ways.
- Problem: the bullet calls one `x` first an "untyped binder" and then "a bare name that names no type", and its new example `(x, k: ZZ32)` repeats its first example `(x, y: ZZ32)`, so a worker reads two cases where there is one and must go back to find "the stops above".
- Confidence: medium.
- Fix: restate the bullet: "In a `typecase` tuple pattern, both paths read a bare name as a type, so `(x, ZZ32)` is refused: 'x is undefined.' Beside an element written as `name: Type`, as `x` in `(x, y: ZZ32)` or `y` in `(x: ZZ32, y)`, the checker and walk's load accept a bare name. The code generator then stops on either library: 'typcase match failure!' (ledger R-964, R-1418). Walk stops when it evaluates the pattern: 'typecase match failure!'. Both stop in the same way on a tuple of names nested beside a type, as `((a, b), ZZ32)`. Give each element a binder and a type." The first sentence can go, since `revival-changes.md`, "Numbers", says the same.

**Flag 5.** compiler.md:183.
- Passage: "It does not hold for an object's value parameters, the other `extends` entries and the static parameters. Nor does it hold for the declaration's own `where`, `excludes` and `comprises` clauses."
- Kind: register (a sentence frame repeated where one frame and a list would do).
- Problem: two sentences of one frame split one list.
- Confidence: low.
- Fix: "It does not hold for these:", then a nested list: an object's value parameters; the other `extends` entries; the static parameters; the declaration's own `where`, `excludes` and `comprises` clauses.

**Flag 6.** compiler.md:183.
- Passage: "The condition holds while the checker checks the `extends` entry itself and every member. It does not hold for an object's value parameters, [...]"
- Kind: a sentence that reads two ways.
- Problem: an object's value parameters are its fields, and a worker can take a field for a member, so it cannot tell which of the two sentences covers a value parameter.
- Confidence: low.
- Fix: "The condition holds while the checker checks the `extends` entry itself and every member declared in the body."

### interpreter.md

**Flag 7.** interpreter.md:35.
- Passage: "Walk, as the checker, takes only a `Boolean` as an `if` condition: 'If clause did not return boolean'."
- Kind: a sentence that reads two ways.
- Problem: "as the checker" can mean "in the role of the checker", the message reads as the message of both paths, and the sentence does not say when walk stops, at load or when the `if` runs.
- Confidence: medium.
- Fix: "Walk, like the checker, takes only a `Boolean` as an `if` condition. On any other value, walk stops when the `if` runs: 'If clause did not return boolean'." The writer confirms that walk stops at run time.

**Flag 8.** interpreter.md:35.
- Passage: "Test a `Maybe` by a binding, `if r <- m`, or by `m.holds`."
- Kind: a term not defined where it is used.
- Problem: a worker new to Fortress does not know what `if r <- m` does or what `m.holds` gives, and in this part "binding" already means a native's binding ("Natives").
- Confidence: medium.
- Fix: "To test a `Maybe` value `m`, write `if r <- m then ... else ... end`: the `then` branch runs with `r` bound to the value of a `Just`, and the `else` branch runs for `Nothing`. Or test `m.holds`, which is `true` for a `Just`." The writer confirms both meanings.

### revival-changes.md

**Flag 9.** revival-changes.md:84.
- Passage: "Bind an element as `name: Type`, as in `(n: ZZ32, s: String) =>`."
- Kind: a sentence that reads two ways; a gotcha.
- Problem: "an element" reads as one element, so a worker types only the element that it uses, as `(x, k: ZZ32) =>`, which the next sentence says passes the checker and then stops the code generator and walk.
- Confidence: medium.
- Fix: "Bind each element as `name: Type`, as in `(n: ZZ32, s: String) =>`."

**Flag 10.** revival-changes.md:84.
- Passage: "A bare name beside such an element, as `x` in `(x, k: ZZ32) =>`, draws no static message."
- Kind: register (a coined phrase; a thing as the subject of a verb of agency).
- Problem: "static message" is not defined, so a worker cannot tell whether walk's check at load counts as static.
- Confidence: medium.
- Fix: "The checker and walk's load accept a bare name beside such an element, as `x` in `(x, k: ZZ32) =>`."

**Flag 11.** revival-changes.md:122.
- Passage: "Under walk, a trait's such method keeps `Any`, so an object below it is refused at load, 'does not define an abstract method declared in type'."
- Kind: lint hit (long25, 26 words); register (a coined phrase, "a trait's such method").
- Problem: "such method" sends the worker back two sentences to find which method, and the sentence is over the length limit.
- Confidence: high.
- Fix: "Under walk, an untyped parameter of a trait's method keeps `Any`. So walk refuses each object below the trait at load: 'does not define an abstract method declared in type'."

**Flag 12.** revival-changes.md:122.
- Passage: "A trait's or object's method also takes it from the one abstract declaration that it implements."
- Kind: register (one word for one thing); a sentence that reads two ways.
- Problem: this part says "define" for a body that provides an inherited abstract method (line 40, and walk's message 'does not define'), `SKILL.md` says "implements" for a component and its apis, and "the one" leaves open what the checker does where a method defines two abstract declarations.
- Confidence: medium.
- Fix: "A parameter of a trait's or object's method also takes its type from the inherited abstract method that the method defines." If the checker treats a method that defines two abstract methods differently, add one sentence for that case.

**Flag 13.** revival-changes.md:122.
- Passage: "Walk runs a function's untyped parameter at `Any`, and types an object's method from the abstract declaration, as the compiled path does."
- Kind: register.
- Problem: "runs a parameter at `Any`" and "types an object's method" are loose verbs, so the worker must work out that each gives the type of an untyped parameter.
- Confidence: low.
- Fix: "Walk gives an untyped parameter of a function the type `Any`, and an untyped parameter of an object's method the abstract method's parameter type, as the compiled path does."

**Flag 14.** revival-changes.md:122.
- Passage: "An object expression's such method runs under walk and is refused compiled."
- Kind: a gotcha; register.
- Problem: the part says that where the paths differ one of them has a defect, but it does not say whether the rule above covers an object expression, so a worker who tests or fixes R-405 cannot tell which path's answer to assert.
- Confidence: medium.
- Fix: "Walk runs an object expression's method with an untyped parameter, and the compiled checker refuses it." Then add which path departs from the rule.

**Flag 15.** revival-changes.md:122.
- Passage: "Inference of a parameter's type is not built, and the row R-405 holds these differences."
- Kind: register (a coda after a comma; a thing as the subject).
- Problem: "these differences" leaves the worker to collect which sentences above state a difference between the paths, and the part elsewhere cites a row as "(R-N)" after the fact.
- Confidence: low.
- Fix: "Inference of a parameter's type is not built. The differences above between walk and the compiled checker are defects (R-405)."

## 4. Undefined terms

- "functions that do work": compiler.md:148.
- "untyped binder" and "bare name", two names for one thing: compiler.md:154.
- "the stops above": compiler.md:154.
- "a binding", for `if r <- m`: interpreter.md:35.
- `m.holds`: interpreter.md:35.
- "static message": revival-changes.md:84.
- "such method": revival-changes.md:122.
- "implements", for a method and an abstract declaration: revival-changes.md:122.

## 5. Gotchas

- compiler.md:148: a worker writes a test of parallel arguments with recursive calls, dotted method calls or calls into another component, and cannot tell whether they fork. Line 149's `VerifyError` for an `atomic` argument depends on the same answer.
- compiler.md:147: a worker reads the `forbid` bullet as a trap of the compiled path, and searches for a difference from walk that the part does not state.
- interpreter.md:35: if walk stops on a `Maybe` condition only when the `if` runs, a team test with such a condition passes until it reaches the `if`. The part does not say when walk stops.
- revival-changes.md:84: "Bind an element" leads a worker to type only the element that it uses, as `(x, k: ZZ32) =>`. The checker accepts it, and the code generator stops.
- revival-changes.md:122: a worker who tests or fixes R-405 for an object expression cannot tell which path's answer to assert.

## 6. Count

Flags: 15. High: 2. Medium: 9. Low: 4. Lint hits: 1 (flag 11).
