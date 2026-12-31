<!-- The cold read of the parts of the fortress-repo skill that the skill writer changed after climb batch 44b (486af1b52..335b4c98f): the lint's output, each changed section restated, the flags, the undefined terms and the gotchas, for the skill writer. -->

# Cold read of fortress-repo, base 486af1b52, head 335b4c98f1

Read as a worker new to the repository. Parts: `SKILL.md`, `compiler.md`, `interpreter.md`, `library.md`, `revival-changes.md`, `tests-running.md`, `tests-writing.md`. `sources.md` also changed, but the task does not name it, so I did not read it. No claim was checked against the code.

## 1. The lint's output

    .claude/skills/fortress-repo/references/revival-changes.md:24: register: long25: [29 words] an object that inherits an abstract functional method from one trait and its body from a sibling trait (neither extends the other), and does not declare the method itself.
    .claude/skills/fortress-repo/references/revival-changes.md:93: register: so_open: [So] So `f(n, 7)` for `n: ZZ64` runs `f(a: ZZ64, b: ZZ64)`, not `f(a: ZZ64, b: ZZ32)`, and `x = 0.1` is `true` for `x: RR32 = 0.1`.
    .claude/skills/fortress-repo/references/revival-changes.md:129: register: long25: [27 words] It does so too where a variable typed `Any`, `Number` or by a type parameter holds one: `a = 3` is `true` for `a: Any` that holds the `ZZ64` 3.

Exit code 1, three hits.

## 2. What I would do after each changed section

- `SKILL.md`, "Fortress as a language", numbers. I expect `x = 0.1` to be `true` for `x: RR32 = 0.1` on both paths. Clear.
- `compiler.md`, "What the two paths share", Dispatch. A compiled call runs only a declaration that the calling component declares or imports. The section does not say whether walk does the same.
- `compiler.md`, "What the compiled path cannot compile yet", `asif`. I expect the refusal also where `r`'s type is a type parameter whose bound overloads `m`.
- `compiler.md`, "The runtime". I expect the class loader to refuse an instance at a size that cannot be computed, whether or not the code reads the size. Clear.
- `compiler.md`, "Traps of the compiled path". I compare an `RR32` in a compiled program through an `RR64` variable. I do not know whether this holds with `FORTRESS_LIBRARY=one`. Two bullets are gone, and nothing in the skill still points to them.
- `compiler.md`, "The checker's gaps", Inference. I pass a function expression directly to an argument. The next bullet, on reductions, has run into this one.
- `compiler.md`, "Running". I would not use `-debug checker`: the bullet gives no place to stop the debugger.
- `compiler.md`, "The checker's time". I expect 80 to 240 seconds, and up to 760 in some busy case.
- `interpreter.md`, "How walk evaluates a program", numerals beside `Any`. I expect `a SEQV 0` to be `true` under walk, against the rules. I cannot tell how to write the call that gives the rules' answer.
- `interpreter.md`, "What walk checks", overloads. Walk also refuses a one-parameter function beside one with no parameters, or beside a varargs one, if the return types do not fit. It accepts a varargs declaration as the cover of an overlap.
- `interpreter.md`, "What walk checks", `override`. I give an `override` a return type that is a subtype of the overridden one's. Clear.
- `interpreter.md`, "The model program". I keep my `<work-dir>` after an edit of the library or the compiler, and take a new one only for a time.
- `library.md`, "Designing a change", two-argument operations. I declare the operation in each type if its first argument must convert. I do not know which operations this means.
- `library.md`, "Designing a change", api headers. I repeat a function's `where` clause, and a trait's or object's, in the api.
- `revival-changes.md`, the opening. A ledger row can hold a limit of the design. I do not know what to do with one.
- `revival-changes.md`, "Dispatch and overloading". I exclude `Number` or `HasRank`, or declare the operator in an object, even if walk loads my program. Clear.
- `revival-changes.md`, "Traits and objects". I compare tuples of four or more by their elements. Two of the library's numbers are an exception to `SEQV`.
- `revival-changes.md`, "Numbers", numerals. A numeral takes the type of the nearest value on its left, then of the next ones, then of those on its right. I cannot state the exceptions surely (flags R8, R11, R12).
- `revival-changes.md`, "Numbers", `=`. Two of the library's numbers compare by value, never by type. I write no conversion for `=`.
- `revival-changes.md`, "Reductions and comprehensions". I write `SUM[\RR64\]` at a field, an assignment, a top-level variable and a method's return. Clear.
- `tests-running.md`, "When to run a whole suite". Some cached apis are now checked by a unit test. I do not know which.
- `tests-running.md`, "Compiled tests". No change of action. Clear.
- `tests-writing.md`, "A test program". `assert(x, y)` on two of the library's numbers compares values, not types.

## 3. The flags

Each flag gives the line in the head's file, the quoted passage, the kind, the problem, the confidence and the fix. Where a fix states behaviour that the passage does not give, it says so, and the writer must confirm it.

### SKILL.md

No flag.

### compiler.md

**C1.** Line 23: "It chooses among the declarations that the calling component declares or imports: functions and functional methods, generic ones too (F-444)." Reads two ways. "It" can be the compiled path, the dispatch method or `OverloadSet`. Confidence: medium. Fix: "The dispatch method chooses among the declarations that the calling component declares or imports: functions and functional methods, generic ones too (F-444)."

**C2.** Line 23, the same sentence. Gotcha left out. The bullet compares the two paths, but the sentence does not say whether walk chooses among the same declarations. A worker who sees a more specific declaration of a third component not run cannot tell a rule from a defect. Confidence: low. Fix: add what walk does, as "Walk chooses among the same declarations", or its difference. The writer must confirm it.

**C3.** Line 78: "where `r` is not an assumption and `r`'s trait overloads `m`, or the bound of `r`'s type variable does". Undefined term. "`r`'s type variable" means the type parameter that is `r`'s type, but the skill defines only "type parameter". Confidence: low. Fix: "where `r` is not an assumption, and `m` is overloaded by the trait that is `r`'s type, or by the bound of the type parameter that is `r`'s type".

**C4.** Line 146: "For `RR32` values `c` and `d`, `c = 0` and `c = d` compile, and overflow the stack when they run (ledger R-528)." Reads two ways. "Until the switch-over, the compiler's prelude" opens another sentence, so a worker cannot tell whether the overflow also shows with `FORTRESS_LIBRARY=one`. Confidence: medium. Fix: "Against the prelude, `c = 0` and `c = d` for `RR32` values `c` and `d` also compile, but overflow the stack when they run (ledger R-528)."

**C5.** Line 146: "Bind `c` at `RR64` first, as `r: RR64 = c`, and compare `r`." Gotcha left out. By `revival-changes.md`, "Numbers", a numeral beside `r` is an `RR64`. So for `c: RR32 = 0.1`, `r = 0.1` is `false`, where `c = 0.1` must be `true`. The workaround changes the answer for a numeral that rounds. The sentence also does not say whether `d` must be bound. Confidence: medium. Fix: add "Bind a numeral that rounds at `RR32` first too, as `t: RR32 = 0.1`, then at `RR64`: `r = 0.1` is `false`." Say what to do with `d`.

**C6.** Line 180: "The checker accepts that form also where a DSL grammar expands to it.- A reduction without its static argument, whose bound names its parameter, such as `SUM`: ...". Reads two ways. The edit removed the line break, so two bullets are one. A worker who looks for the reductions' gap in the list of "The checker's gaps" does not find its bullet. Confidence: high. Fix: put the line break back before "- A reduction without its static argument".

**C7.** Line 180: "The checker accepts that form also where a DSL grammar expands to it." The second question finds it. The sentence led to a gap that the edit removed. It now changes no action: the sentence before it gives the rule. Confidence: medium. Fix: delete.

**C8.** Line 211: "To step with a debugger into the check that refuses an expression, use `-debug checker` in the same way. The checker then checks each such expression twice more." A worker must search. The bullet names no method for the breakpoint, and does not say how to attach a debugger to `bin/fortress`. "Each such expression" can be each expression, or each refused one. Confidence: medium. Fix: name the class and method for the breakpoint, and write "The checker then checks each refused expression twice more." If no worker uses a debugger, delete the bullet.

**C9.** Line 211: "Nested refusals multiply the compile's time." Register. An abstract noun is the subject of an act. Confidence: low. Fix: "So a compile takes much longer where a refused expression holds another one."

**C10.** Line 259: "takes `<out-file> <scratch>` and about 80 to 240 seconds, and 500 to 760 beside the gate's suites." Reads two ways. "Beside" can mean "in comparison with". The edit also removed "more under load", so a worker whose run takes 400 s beside other agents takes it for a slowdown of its change. Confidence: medium. Fix: "It takes about 80 to 240 seconds. It takes longer under load: 500 to 760 seconds while the gate's suites run on the same machine."

### interpreter.md

**I1.** Line 44: "To call as the rules do, give each operand its number type." Reads two ways. It can mean: declare `a` at `NN32`, which is another program, where `a SEQV 0` is `true` by the rules too. Or it can mean: bind the numeral at its default type. The old text showed the form, `z = 0` then `a = z`; the new one shows none. Confidence: high. Fix: "To get the rules' answer, bind the numeral at its default type first, as `z: ZZ32 = 0`, and write `a SEQV z`." The writer must confirm it.

**I2.** Line 44: "It departs only where the numeral rounds, as `a = 0.1` for the `RR32` nearest 0.1, or at a program's own number type." Reads two ways. "It" can be `=` or walk. The sentence gives neither walk's answer nor the rules', so a worker cannot write the `XXX` test that the paragraph above asks for. Confidence: medium. Fix: "So `=` departs from the rules only in two cases. One is a numeral that rounds: for `a: Any` that holds the `RR32` nearest 0.1, `a = 0.1` is `true`, where the rules' answer is `false`. The other is a value of a program's own number type." The writer must confirm the two answers.

**I3.** Line 77: "One is two top-level functions without static parameters, one with one parameter and one with none or more." Reads two ways. "None or more" reads as "zero or more", which holds one parameter too. Confidence: high. Fix: "One is two top-level functions without static parameters, one with one parameter, the other with none, or with two or more."

**I4.** Line 77: "It loads that method also beside an inherited `m(x: Any)` and `m(a: ZZ32, b: ZZ32)` together, whose overlap the method covers." Reads two ways. The subject of the sentence before is "the varargs method's receiver", so "It" points to the receiver. Confidence: medium. Fix: "Walk also loads `m(xs: ZZ32...)` beside an inherited `m(x: Any)` and an inherited `m(a: ZZ32, b: ZZ32)`, because it covers their overlap."

**I5.** Lines 77 and 78: "Walk keeps the team's check and messages for the pairs below", then "For example, it refuses `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`: "fails the Return Type Rule"." The two passages disagree. The first says that a pair in the list gets a message of the team's. The example gets a message of the rules. Line 77 also gives `v(xs: ZZ32...)` beside `v(p: (ZZ32, ZZ32))` the message "ambiguity in overlapping rest (...) parameters". But `v(p: ...)` has one parameter, so line 78 applies to it too. A worker who writes a `load_exception_contains` key cannot tell which message to match. Confidence: medium. Fix: in line 78, write "For these two kinds, walk checks the three rules and gives their messages", and say which message the `v` pair gets.

**I6.** Line 78: "Walk checks no other pair of lists of different lengths but the three pairs above". Reads two ways. The same bullet now says that the lists of a varargs pair "can differ in length", and that walk checks them. So read by itself, the sentence is false. Confidence: medium. Fix: "Walk checks two lists of different lengths only in this case and in the three pairs above".

**I7.** Line 78: "it refuses `m(x: Any): String` beside `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`". Reads two ways. The bullet covers functions and dotted methods. For methods the receiver counts, and the example does not say which type declares each. Confidence: low. Fix: "it refuses an object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32, xs: ZZ32...): ZZ32`", if that is the case.

**I8.** Line 107: "Walk also refuses an `override` whose return type is no subtype of that of a declaration that it overrides, where both write one." Register. "That of a declaration that" must be read twice. Confidence: low. Fix: "If an `override` and a declaration that it overrides both write a return type, the `override`'s must be a subtype of the other's, or walk refuses it."

**I9.** Line 202: "It never compiles those files again. After you change the library or the compiler, the `link` of each check makes again the library components that changed." Reads two ways. The first sentence says never, and the second says again. No sentence before says that the script runs `link`. Confidence: medium. Fix: "The script itself does not compile them again. It links each check, and `link` compiles again the library components that your change makes stale."

**I10.** Line 202: "the library components that changed". Gotcha left out. After an edit of the compiler, no component changed. By `SKILL.md`, "The caches", an entry's hash covers the build, so `link` makes every component again. A worker expects a short run, and the three checks can take many minutes. Confidence: medium. Fix: "After an edit of the library, `link` compiles the edited components and those that depend on them. After an edit of the compiler, it compiles every component." The writer must confirm this, and whether each of the three checks repeats it.

**I11.** Line 202: "The answer is right, but the check takes longer. For a time to compare, give the script a new `<work-dir>` ...". Register. "Answer" is a second word for the check's verdict, and "a time to compare" is coined. Confidence: low. Fix: "The verdict is still right, but the check's time is longer. If you compare the check's time with another, give the script a new `<work-dir>` whose parent holds no `onelib-jars`."

### library.md

**L1.** Line 40: "The trait is not the type to convert to." Reads two ways. It can be the reason for the sentence before, or an instruction: do not convert to a trait. Neither helps a worker who does not know why a method in a trait stops the conversion of `self`. Confidence: high. Fix: make it the reason, as "No value converts to a trait, and the first argument's declared type there is the trait." The writer must confirm it.

**L2.** Line 40: "If a two-argument operation has its only body in a trait, its first argument is never converted." Undefined term. "Operation" can be a function, a functional method, a dotted method or an operator. The sentence also does not say what a worker sees: a refused call, or a body run at the wrong type. Confidence: medium. Fix: "If a functional method `f(self, other: T)` has its only body in a trait, a call never converts its `self` argument, so a call that needs that conversion is refused." The writer must confirm the outcome.

**L3.** Line 44: "A function's header is its name, ..., and its return type. Its `where` clause counts too." The second question finds it. One definition stands in two sentences, and "counts" replaces "is part of the header". Confidence: low. Fix: put "its `where` clause" into the list, and delete the second sentence.

**L4.** Line 44: "Give a trait or object the component's `where` clauses too, its own and those of its `extends` entries (F-612)." Reads two ways. The sentence does not name the api. Two sentences later, "Give them the api's names" asks for an edit of the component. So a worker can edit the wrong file. Confidence: medium. Fix: "In the api, write a trait's or an object's `where` clauses, and those of its `extends` entries, as the component writes them (F-612)."

### revival-changes.md

**R1.** Line 9: "It holds a defect, a limit of the design, or a case that no rule decides yet." Undefined term. The skill says what to do with a defect and with an open case (`tests-writing.md`, "How a defect is recorded"). It does not say what to do with a limit of the design: repair it, test it or leave it. Line 58 uses the term for tuples of four or more. Confidence: medium. Fix: define it with its action, as "a limit of the design, which you leave as it is and for which you write no `XXX` test". The writer must confirm the action.

**R2.** Line 24: "an object that inherits an abstract functional method from one trait and its body from a sibling trait (neither extends the other), and does not declare the method itself." Lint hit, long25. Confidence: high. Fix: "an object that inherits an abstract functional method from one trait and its body from another, where neither trait extends the other. Declare the method in the object."

**R3.** Line 26: "but only while its cache lacks the library's entries ("Silent defects", below)". The second question finds it. Line 32 states the same limit: "every run whose cache already holds the library's entries loads them". Confidence: low. Fix: "Walk refuses such a program at load, "fails the Meet Rule", but not on every run ("Silent defects", below)."

**R4.** Line 51: "The exception is `=` on two of the library's numbers, however their variables are typed ("Numbers", below)." Reads two ways. The rule is for a type that declares no `=`. By line 129, each number type declares its own `=`, so numbers are no exception to it. A worker then asks whether a program's own number type without an `=` is one. Confidence: medium. Fix: "Two of the library's numbers compare by value instead, however their variables are typed ("Numbers", below)."

**R5.** Line 51: "`SEQV` is spelled `≣`, `SEQV` or `===`. On both paths:", then "values of different types are never equivalent". Reads two ways. With the exception put before it, the list can describe `=` or `SEQV`. For two numbers of different types, the two now answer differently. Confidence: low. Fix: "On both paths, `SEQV` compares in this way:".

**R6.** Line 58: "Compare the elements, or nest a pair or a triple." A worker must search. It does not say what to nest in what, or that the inner pair compares by its own `=`. Confidence: low. Fix: "Compare the elements, or write nested pairs, as `((s, 1), (2, 3)) = ((t, 1), (2, 3))`." The writer must confirm that the inner strings compare by text.

**R7.** Line 93: "So `f(n, 7)` for `n: ZZ64` runs ...". Lint hit, so_open. Confidence: high. Fix: "For example, `f(n, 7)` for `n: ZZ64` runs ...".

**R8.** Line 95: "so a numeral with no other value beside it keeps its default." Reads two ways. Lines 97 and 105 say another thing: with no value beside it, a numeral "picks the most specific declaration that can take it". For `f(a, 5)` with `a: Any`, one rule gives `ZZ32`, and the other can give `NN32`, as `k(5)` runs `k(x: NN32)`. Confidence: high. Fix: "A value typed `Any` or `Number` has no known type, so it does not count as a value beside the numeral." Then line 105 gives the one rule. If the default holds here, say so in line 105.

**R9.** Lines 95 and 97: "The nearest value on the numeral's left decides, then the next one on its left, then those on its right" and "the next one decides". Register. A value is the subject of a verb of judgement. Confidence: low. Fix: "The numeral takes the type of the nearest value on its left, else of the next one on its left, else of the nearest one on its right."

**R10.** Line 97: "If none is left, the call runs as with no value beside the numeral (below):". Reads two ways. The colon opens the list of exceptions, and "(below)" points past the list to line 105. A reader takes the list for the cases with no value. Confidence: medium. Fix: "Rule 1 has the exceptions below. In each, the numeral skips that value and takes the type of the next one. With no value left, the last paragraph of this rule holds, "In a call with no value beside it"."

**R11.** Lines 100 and 103: "No declaration takes the numeral at the value's type, or only one over a supertype, such as `Any`" and "If the declaration over the supertype is the only one, rule 1 holds". Reads two ways. "Only one over a supertype" is an exception to rule 1 in line 100, and rule 1 holds for it in line 103. The two sentences count different sets: the declarations that take the numeral at the value's type, and all the declarations. Confidence: high. Fix: line 100, "No declaration takes the numeral at the value's own type, and another declaration takes it at another type: ...". Line 103, "If every declaration that fits takes the numeral at a supertype of the value's type, rule 1 holds: ...".

**R12.** Line 101: "The declaration that the call runs takes the two at different types." Reads two ways. "The two" has no antecedent. If it means the value and the numeral, the case holds `h(a: ZZ64, b: ZZ32)` of the bullet above as well. The numeral's type helps choose the declaration, so a worker cannot use the declaration to find the type. Confidence: high. Fix: state the case by its declarations, as "The operation takes its two arguments at types that need not agree, as a power does: its exponent is of any integer type. So the 10 of `10^n` is a `ZZ32` for `n: ZZ64`, and `10^n` overflows from `n = 10` on." The writer must confirm the bound of the case.

**R13.** Line 101: "For a wide power, bind the base first, as `ten: ZZ64 = 10`." Register. "Wide power" is coined. Confidence: low. Fix: "For a power that a `ZZ32` cannot hold, bind the base first, as `ten: ZZ64 = 10`."

**R14.** Line 103: "But an argument of a varargs parameter of such a type stands by itself". Undefined term. "Stands by itself" is coined for "has no value beside it", and "such a type" reaches back to "supertype". Confidence: medium. Fix: "But a numeral passed to a varargs parameter of a supertype, such as `Any`, has no value beside it. So the 7 of `p(n, 7)` for `p(xs: Any...)` is a `ZZ32`."

**R15.** Line 129: "It does so too where a variable typed `Any`, `Number` or by a type parameter holds one: ...". Lint hit, long25. Confidence: high. Fix: "It also does so where a variable is typed `Any`, `Number` or by a type parameter. For example, `a = 3` is `true` for `a: Any` that holds the `ZZ64` 3."

**R16.** Line 129: "Where no type takes both, as a `ZZ64` and an `RR64`, `=` compares two of the library's numbers by their exact values." Gotcha left out. The paragraph does not say whether `=/=`, `<` and `CMP` do the same. A worker writes `n < x` for a `ZZ64` and an `RR64`, as it writes `n = x`. By line 119, a lossy conversion must be written out, so the call can be refused. Confidence: medium. Fix: add one sentence that says which of `=/=`, `<`, `<=`, `>`, `>=` and `CMP` take such a pair, and that the others need `n.asRR64`.

**R17.** Line 129: "the written `n.asRR64 = x` rounds first". Register. An equation is the subject of "rounds". Confidence: low. Fix: "`n.asRR64` rounds `n`, so `n.asRR64 = x` can be `true` for two unequal numbers. Write `n = x`."

### tests-running.md

**T1.** Line 91: "the round trip of the `.tfi` and `.tfs` caches, but for the apis that `TreeReadBackJUTest` reads back;". A worker must search. The next paragraph asks a worker to say in its report whether its own tests are the only check. It cannot answer without the list of the apis. "Round trip" is not defined, and "but for" reads as "if not for". Confidence: medium. Fix: "that walk reads back from a `.tfi` or `.tfs` entry the tree that it wrote, except for the apis that `TreeReadBackJUTest` names in its source;", if its source names them.

### tests-writing.md

**W1.** Line 32: "Otherwise they compare two of the library's numbers by their exact values, and any other two values by `SEQV` (`revival-changes.md`, "Traits and objects")." Gotcha left out. An `assert(x, y)` on two numbers no longer checks the type: it passes for a `ZZ32` 7 beside a `ZZ64` 7. A worker who tests which type a numeral or an operator gives writes a test that cannot fail. Confidence: medium. Fix: add "So `assert(x, 7, msg)` does not check `x`'s type. To check it, assert `x.ilkName` (`interpreter.md`, "Natives")."

**W2.** Line 32, the same sentence. The pointer leads to `SEQV` only. The rule for numbers is in "Numbers". Confidence: low. Fix: "... by their exact values (`revival-changes.md`, "Numbers"), and any other two values by `SEQV` (the same part, "Traits and objects")."

## 4. The undefined terms

- "it" for the dispatch method: `compiler.md`, line 23.
- "`r`'s type variable": `compiler.md`, line 78.
- "each such expression": `compiler.md`, line 211.
- "beside the gate's suites": `compiler.md`, line 259.
- "its number type", for an operand: `interpreter.md`, line 44.
- "the `link` of each check": `interpreter.md`, line 202.
- "two-argument operation": `library.md`, line 40.
- "a limit of the design": `revival-changes.md`, line 9.
- "the two": `revival-changes.md`, line 101.
- "wide power": `revival-changes.md`, line 101.
- "stands by itself": `revival-changes.md`, line 103.
- "round trip": `tests-running.md`, line 91.

## 5. The gotchas

- A worker takes a compiled call that skips a declaration of a component that the caller does not import for a defect, or the reverse: `compiler.md`, line 23.
- A worker compares `r = 0.1` for `r: RR64 = c` and gets `false`, where `c = 0.1` is `true` by the rules: `compiler.md`, line 146.
- A worker takes a count stage of 400 s beside other agents for a slowdown of its change: `compiler.md`, line 259.
- A worker matches the team's message where walk gives the message of a rule, or the reverse, for a varargs pair: `interpreter.md`, lines 77 and 78.
- A worker expects a short compiled check after an edit of the compiler, and every library component compiles again: `interpreter.md`, line 202.
- A worker edits the component's `where` clause where the api's is to change: `library.md`, line 44.
- A worker writes an `XXX` test for a limit of the design: `revival-changes.md`, line 9.
- A worker writes `n < x` for a `ZZ64` and an `RR64`, because `n = x` works: `revival-changes.md`, line 129.
- A worker tests the type of a number with `assert(x, y)`, and the test cannot fail: `tests-writing.md`, line 32.

## 6. The count

45 flags: 10 high, 21 medium, 14 low. 3 lint hits, all in `revival-changes.md` (R2, R7, R15), counted among the 10 high.

By part: `SKILL.md` 0, `compiler.md` 10, `interpreter.md` 11, `library.md` 4, `revival-changes.md` 17, `tests-running.md` 1, `tests-writing.md` 2.
