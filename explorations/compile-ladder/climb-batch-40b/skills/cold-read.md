# Cold read: fortress-repo, climb batch 40b's landing

Base: 43ca3b62d. I read three parts as a worker new to the repository: `references/compiler.md`, `references/interpreter.md` and `references/revival-changes.md`. The diff changes seven passages: compiler.md lines 88 and 178, interpreter.md lines 45, 75 and 90, revival-changes.md lines 19 and 122.

## 1. The lint

Command, from /home/user/fortress:

    python3 explorations/coordinator/tools/skills-lint.py --since 43ca3b62d .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/revival-changes.md

Output: none. It printed no line and exited 0. Lint hits: 0.

## 2. What I would do differently, section by section

compiler.md, "What the compiled path cannot compile yet" (line 88). I would write a compiled program in which an object extends a generic trait at a tuple or an arrow type, and expect it to compile. I would expect an overloaded generic call on that object to run. I cannot state the limits. The sentence does not say against which library it compiles, and "a generic dispatch that reads it" does not say which calls run.

compiler.md, "The checker's gaps", "Inference:" (line 178). I would pass `fn x => ...` without a parameter type where an arrow type is expected, and apply `(fn x => x + 1)(3)` directly. I would expect the checker to accept both. In a DSL grammar, I would not know what to do. The section names a refusal, but gives neither its message nor a way around it.

interpreter.md, "How walk evaluates a program" (line 45). I would expect walk to convert a numeral body to the declared return type, in a function expression too. So I would assert the rules' answer in a plain test, not in an `XXX` test. For any other body, I would write the value at the declared type.

interpreter.md, "What walk checks", the team's pairs (line 75). I would count a functional method of a generic trait or object as generic, also without static parameters of its own. Beside a generic or a plain function, I would expect the rules' messages for it. I would expect the team's messages only for two plain declarations. I am not sure that "Here" reaches the sentence "For every pair of functions of which at least one is generic" in line 72.

interpreter.md, "What walk checks", the departures (line 90). Beside a functional method of `FortressLibrary`, I would expect walk to load a more specific top-level function, and a call to run the method. Beside a trait of the same component, I would expect the refusal 'the top-level function is more specific than the functional method', unless another rule's message comes first. I cannot state the case of a trait in another component of the program.

revival-changes.md, "Dispatch and overloading" (line 19). I would not write a top-level function more specific than a functional method of its name. I would expect walk's and the checker's refusals as above, and the silent defect beside `FortressLibrary`: walk runs the method, and the compiled path runs the function. The same limit holds: a trait in another component of the program is not covered.

revival-changes.md, "Implementation limits" (line 122). I would write every parameter type, also in an object expression's method, because the compiled checker refuses an untyped one there. I would read "a parameter without a type" in the rule's first sentence as every parameter, a function expression's included. That conflicts with compiler.md line 178.

## 3. The flags

### compiler.md

**C1.** Line 88. "A tuple or an arrow type as that static argument compiles too, and a generic dispatch that reads it runs."
- Kind: detail that changes no action (repair history), and a term not defined where it is used.
- Problem: "a generic dispatch" is not a term of the skill, so a worker cannot tell which calls run. The clause only says that a failure no longer happens, and a worker new to the repository does not expect that failure.
- Confidence: high.
- Fix: delete ", and a generic dispatch that reads it runs".

**C2.** Line 88. "compiles too".
- Kind: a sentence that reads two ways.
- Problem: "too" can mean "against the one library, as the array type in the sentence before" or "against both libraries". A worker who writes a test against the compiler's prelude cannot tell whether it compiles.
- Confidence: medium.
- Fix: name the library: "A tuple or an arrow type as that static argument compiles against both libraries." Or "against the one library", whichever holds.

**C3.** Line 88. The sentence adds a fourth instance of one frame: "compiles with `Any` as the static argument", "With `Bottom` or `Self` there, ... refuses", "An abbreviated array type as that static argument ... compiles", "A tuple or an arrow type as that static argument compiles too".
- Kind: register (a sentence frame repeated for each item of a list).
- Problem: the worker must collect four sentences to learn which static arguments compile, and against which library.
- Confidence: low.
- Fix: keep the definition of an abbreviated type, then: "A trait or object that extends a generic trait compiles with these static arguments: `Any`; a tuple or an arrow type; and, against the one library, an abbreviated array type, as in `object O extends Holder[\RR64[3]\]`. With `Bottom` or `Self` there, the code generator refuses the declaration." Name the library of the tuple case as C2 says.

**C4.** Line 178. "Applied where it stands, as `(fn x => x + 1)(3)`, it takes it from its argument."
- Kind: register (a coined phrase), and a sentence that reads two ways.
- Problem: "where it stands" is a coined phrase that `revival-changes.md` uses with another meaning ("A numeral converts where it stands"). The two "it"s make the worker work out what takes what.
- Confidence: medium.
- Fix: "A function expression applied directly to an argument, as `(fn x => x + 1)(3)`, gives its parameter the argument's type."

**C5.** Line 178. "The checker refuses that form where a grammar's template wrote it (ledger R-1441)."
- Kind: a term not defined where it is used; register (a thing as the subject of "wrote"); a sentence that reads two ways ("that form").
- Problem: "a grammar's template" is not defined. In this part and in SKILL.md, "template" means the template class of a generic declaration (compiler.md line 98, SKILL.md line 90), so a worker can look for the fault in generics. "That form" can be the applied form, or both forms of the two sentences before.
- Confidence: high.
- Fix: "Where a DSL grammar expands to a function expression applied directly to an argument, the checker refuses it (ledger R-1441)."

**C6.** Line 178, the same sentence.
- Kind: a gotcha that the passage leaves out.
- Problem: the sentence gives neither the refusal's message nor what to write instead. A worker who meets the refusal in a grammar cannot recognize it or get past it.
- Confidence: medium.
- Fix: add the message and the action: "...: '<message>'. In the grammar, write the parameter's type."

### interpreter.md

**I1.** Line 45. "A numeral body converts, also in a function expression."
- Kind: detail that changes no action (repair history).
- Problem: "also in a function expression" is there only because a function expression once did not convert. A worker new to the repository has no reason to think that it differs.
- Confidence: medium.
- Fix: "A numeral body converts."

**I2.** Line 45. "Write the value at the declared type."
- Kind: a sentence that reads two ways.
- Problem: the sentence now follows the sentence on numerals. A worker can read it as "write a numeral at the declared type too", as `8.0` for an `RR64` result.
- Confidence: low.
- Fix: move it before the numeral sentence: "... returns the `NarrowOf` (ledger R-387). Write the value at the declared type. A numeral body converts."

**I3.** Line 75. "a pair that is neither two generic declarations nor a generic one beside a plain one. Here a generic trait's or object's functional method without static parameters of its own counts as a generic declaration;"
- Kind: a sentence that reads two ways.
- Problem: "Here" can mean this item only, or the whole check, with the sentence "For every pair of functions of which at least one is generic" in line 72. Read as this item only, a plain function beside such a method is under neither the rules' check nor the team's check.
- Confidence: medium.
- Fix: put the count in line 72, and shorten the item. In line 72, after "For every pair of functions of which at least one is generic, ...": "A functional method of a generic trait or object counts as generic, also without static parameters of its own." The item: "a pair of which neither declaration is generic;".

**I4.** Line 75, and line 90 ("plain or generic"). "a plain one".
- Kind: a term not defined where it is used.
- Problem: the skill does not define "plain" for a declaration without static parameters. SKILL.md uses "plain" only in "plain Java values".
- Confidence: low.
- Fix: write "a declaration without static parameters" for "a plain one", and "with or without static parameters" for "plain or generic". With the fix of I3, the item does not need the word.

**I5.** Line 90. "Beside a trait of the same component, it refuses such a function" and "The checker refuses such a function beside the program's own trait".
- Kind: a gotcha that the passage leaves out, and a sentence that reads two ways.
- Problem: the bullet gives walk's answer beside `FortressLibrary` and beside a trait of the same component, but not beside a trait of another component of the program. It names the trait in two ways ("a trait of the same component", "the program's own trait"), so a worker cannot tell whether the checker's case is the same case.
- Confidence: medium.
- Fix: use one phrase for walk and the checker, and state the third case: "Beside a functional method of a trait of the same component, it refuses such a function: '...'. Beside a trait of another component of the program, it <loads / refuses> the function." The writer gives the answer.

**I6.** Line 90. "A pair that another rule refuses keeps that rule's message."
- Kind: register (a thing as the subject of a verb of agency).
- Problem: a pair does not keep a message: walk gives one. A worker who writes a `load_exception_contains` key must work out which message walk prints.
- Confidence: medium.
- Fix: "If another rule also refuses the pair, walk gives that rule's message."

### revival-changes.md

**R1.** Line 19. "Beside a trait of the same component, walk refuses it at load: 'the top-level function is more specific than the functional method'."
- Kind: a gotcha that the passage leaves out.
- Problem: the bold rule holds "also within one component", so it holds across components too. The paragraph gives walk's answer only for the same component and for `FortressLibrary`. A worker whose trait is in another component of the program cannot predict what walk does.
- Confidence: medium.
- Fix: state the third case, as in I5.

**R2.** Line 19. "A pair that another rule refuses keeps that rule's message."
- Kind: register (a thing as the subject of a verb of agency), and a term not defined where it is used.
- Problem: the paragraph calls nothing a pair, so a worker must guess that the pair is the function and the method.
- Confidence: medium.
- Fix: "If another rule also refuses the function, walk gives that rule's message."

**R3.** Line 19. "Declare its body as a functional method of the subtype, or give the function its own name."
- Kind: a sentence that reads two ways.
- Problem: the inserted sentences put "that rule's message" between the function and "its". So "its body" no longer points plainly to the function.
- Confidence: low.
- Fix: "Declare the function's body as a functional method of the subtype, or give the function its own name."

**R4.** Line 19. The two inserted walk sentences: "Beside a trait of the same component, walk refuses it at load: '...'." and "A pair that another rule refuses keeps that rule's message."
- Kind: detail that changes no action (a fact stated twice).
- Problem: interpreter.md line 90 states both facts, and the old text of this paragraph pointed there. The writer must now keep two places in step.
- Confidence: low.
- Fix: replace the two sentences with "Walk refuses it at load only beside a trait of the same component (`interpreter.md`, "What walk checks")." With this fix, R1 and R2 move to interpreter.md (I5, I6).

**R5.** Line 122. "Inference of a declaration's parameter type is not built."
- Kind: a sentence that reads two ways, and a gotcha that the passage leaves out.
- Problem: the change narrows "a parameter's type" to "a declaration's parameter type", to leave out a function expression. But the rule's first sentence still says that the checker refuses "a parameter without a type". The part does not say that a function expression is not a declaration, or that the checker infers its parameter's type (compiler.md line 178). A worker who reads this part alone takes `fn x => x + 1` at an expected arrow type as refused, and can record a false defect.
- Confidence: medium.
- Fix: restate the first sentence as "The compiled checker refuses a declaration's parameter without a type, ...", and the narrowed sentence as "The checker infers only a function expression's untyped parameter (`compiler.md`, "The checker's gaps", "Inference:")."

**R6.** Line 122. "Walk gives a function's untyped parameter the type `Any`, and an object's or object expression's method the abstract method's type."
- Kind: a sentence that reads two ways.
- Problem: the second clause says that walk gives a method a type, so a worker can read it as the method's whole type, not its untyped parameter's type. The sentence also does not say whether "a function" includes a function expression.
- Confidence: low.
- Fix: "Walk gives a function's untyped parameter the type `Any`. In an object's or object expression's method, walk gives an untyped parameter the type of the abstract method's parameter." Say whether the first sentence includes a function expression.

**R7.** Line 122. "The compiled checker refuses an object expression's untyped parameter."
- Kind: a sentence that reads two ways.
- Problem: it follows the sentence in which a trait's or object's method takes the type from the abstract method that it defines. A worker can read it as "refuses it also where an abstract method gives the type" or as "refuses it unless an abstract method gives the type".
- Confidence: low.
- Fix: "The compiled checker refuses an object expression's untyped parameter, also where an inherited abstract method gives its type." Use this only if it is the rule; else state the other reading.

## 4. Undefined terms

- "generic dispatch": compiler.md line 88.
- "a grammar's template", where "template" already means a generic declaration's template class: compiler.md line 178.
- "applied where it stands": compiler.md line 178.
- "plain", for a declaration without static parameters: interpreter.md line 75.
- "pair", for the function and the method: revival-changes.md line 19.

## 5. Gotchas

- compiler.md line 88: a worker who writes a test against the compiler's prelude, with a tuple or an arrow type as the static argument, cannot tell whether it compiles.
- compiler.md line 178: a worker whose DSL grammar expands to an untyped function expression applied to an argument meets a refusal. The part gives neither its message nor a way past it.
- interpreter.md line 90 and revival-changes.md line 19: a worker whose trait is in another component of the program, not `FortressLibrary`, cannot predict whether walk loads or refuses a more specific top-level function.
- revival-changes.md line 122: a worker who reads only this part takes the checker to refuse every untyped parameter, a function expression's at an expected arrow type included. It can record a false defect or rewrite a valid test.

## 6. Count

Flags: 19. High: 2 (C1, C5). Medium: 10 (C2, C4, C6, I1, I3, I5, I6, R1, R2, R5). Low: 7 (C3, I2, I4, R3, R4, R6, R7). Lint hits: 0.
