I fixed 15 of the cold read's 19 flags and left 4, in one commit, `e4c7f1e27d`. The lint passes on all four changed files, and nothing is pushed.

## The fixes and their reasons

**`compiler.md`, a tuple or an arrow type as a generic trait's static argument**
- **Problem:** the sentence did not say which library this compiles against. Its clause "a generic dispatch that reads it runs" used a term the skill never defines, and it only said that an old failure no longer happens.
- **Now:** "A tuple or an arrow type as that static argument compiles against the compiler's prelude."
- **Ground:** F-268. Its two tests are compiled tests with no library key, so they run against the prelude.

**`compiler.md`, "Inference:"**
- **Problem:** "applied where it stands" is a phrase the skill uses elsewhere with another meaning. "A grammar's template" could send a worker to look at generic templates. The refusal had no message, so a worker could not recognize it.
- **Now:** "A function expression applied directly to an argument, as `(fn x => x + 1)(3)`, gives its parameter the argument's type. Where a DSL grammar expands to that form, the checker refuses it: 'Could not determine all parameter types of function expression.' (ledger R-1441)."
- **Ground:** the message is in `Functionals.scala:2414`. I added no workaround.

**`interpreter.md`, "How walk evaluates a program"**
- **Problem:** "also in a function expression" was repair history. A worker could also read "Write the value at the declared type" as a rule for numerals too.
- **Now:** "Write the value at the declared type. A numeral body converts."

**`interpreter.md`, "What walk checks", the pairs list**
- **Problem:** "Here … counts as generic" could be read as applying to that list item only. Read that way, a plain function beside such a method would fall under neither check. The list item also used "plain" for a declaration, a word the skill does not define.
- **Now:** the main sentence of the check says: "In this check, a generic trait's or object's functional method without static parameters of its own is generic." The item reads: "a pair that is neither two generic declarations nor a generic one beside a declaration without static parameters;".
- **Ground:** `OverloadedFunction.validOnDeclaredDomains` and `traitMethod`.
- **Departure from the reader's fix:** the reader proposed "a pair of which neither declaration is generic". I did not take it, because a method with its own static parameters still falls under the team's check, and that wording would hide this.

**`interpreter.md`, the bullet on a top-level function more specific than a functional method**
- **Problem:** "a pair … keeps that rule's message" gave a pair an action, so a worker writing a test key had to work out which message walk prints. The bullet also said "plain or generic".
- **Now:** "with or without static parameters", and "If another rule also refuses the pair, walk gives that rule's message."

**`revival-changes.md`, "Dispatch and overloading"**
- **Problem:** "pair" was not defined in that paragraph, and "its body" no longer pointed plainly to the function.
- **Now:** "If another rule also refuses the function, walk gives that rule's message. Declare the function's body as a functional method of the subtype, or give the function its own name."

**`revival-changes.md`, "Implementation limits"**
- **Problem:** a worker who reads only this part would take every untyped parameter as refused, a function expression's included. It could then record a false defect. "An object's method the abstract method's type" also read as the method's whole type. Last, "refuses an object expression's untyped parameter" could be read two ways.
- **Now:**
  - "The compiled checker refuses a declaration's parameter without a type, …"
  - "In an object's or object expression's method, walk gives an untyped parameter the abstract method's parameter type."
  - "The compiled checker refuses an object expression's untyped parameter, also where an inherited abstract method gives its type."
- **Ground:** ledger R-405. I reworded sentences and added no new sentence, so the admission test does not apply.

## The flags left as they were

- **Merging the four static-argument sentences in `compiler.md` (low):** the merged sentence would have to name a library for each kind of argument. I have checked only the tuple case's library, so I left the four sentences as they are.
- **Walk beside a trait of another component of the program (`interpreter.md` and `revival-changes.md`, two medium flags):** the record does not settle what walk does there. Neither F-486 nor R-1425 covers that case, and no run has been made.
- **Replacing the two walk sentences in "Dispatch and overloading" with a pointer to `interpreter.md` (low):** the orientation judge installed those sentences after a quiz reader went wrong without them. A pointer would undo that.

## Decisions not taken

- **The tuple case's library:** I named only the compiler's prelude.
  - **Alternative:** "both libraries", if a run against the one library shows that it compiles there too.
- **Function expressions under walk:** the "Implementation limits" sentence says walk gives "a function's untyped parameter" the type `Any`. It still does not say whether that includes a function expression. No entry I read settles it.

## Points for the coordinator

- **The other-component case:** one walk probe would settle what walk does beside a trait of another component of the program. Without it, a worker in that case cannot predict a load or a refusal.
- **The DSL refusal:** the "Inference:" bullet now names this refusal. Its row is R-1441, which is open.
---
session 83ed9093-1a5f-4f65-9a49-25560f9c1832 turns 16 cache writes 18993 reads 806784 output 9691 labels {'ephemeral_1h_input_tokens': 18977, 'ephemeral_5m_input_tokens': 0}
