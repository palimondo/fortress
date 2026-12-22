The cold read's flags are handled in commit `e8da25e2cb`, on `main` and not pushed. Of the 41 flags, I fixed 35, two of them in part, and left six. The lint now has no hits on the changed files. I ran no program; I checked each new fact in the record or the code.

`revival-changes.md` is now 23,471 characters. The orientation's judge had measured 23,246 for its installed text.

## What changed, and why

**`SKILL.md`, "The phases"**
- A worker could not tell what `Map`, `QuickSort` and `Set` are, and would look for the fault in its own program. The text now says that the checker refuses these components of the library. It adds that a program that uses one does not yet run on the compiled path with `FORTRESS_LIBRARY=one`. (R-1649, R-1660, R-1466)

**`compiler.md`**
- **Class loader:** "reads as a value" could mean "looks like a value". The text now speaks of an instance "whose code uses as a value a size that cannot be computed". (F-140)
- **JUnit tests of tasks:** a worker could fork from JUnit's own thread and run the last task outside the pool. The text now says to start one task in the pool, which forks the others and runs the last one itself. It has its own bullet, because it stood in a passage about variables. (F-613, `ArrayStoreJUTest`)
- **Size conditions, the example:** it used functions that the text had not declared. It now follows the declaration of `g`: "It also refuses `g[\1\]` passed as an argument." The list of places where the checker checks a condition now includes a function used as a value. (F-547)
- **Size conditions, objects:** "An object's condition holds" had two readings. The text now says: "Inside the methods and coercions of a trait or object, its own `where` clause counts as such a clause." (`Decls.scala:59-68`)

**`interpreter.md`, "What walk checks"**
- **`opr` static parameters:** a worker could not picture a method named by one, or tell what goes wrong. The text now has an example, the trait `Baz`, and names the forms infix, prefix and postfix.
  - If the component does not instantiate the trait, walk checks the method beside every operator of that form.
  - If it does, walk loads an invalid pair until a call runs it. This now stands in the list of walk's departures. (F-607, R-1642)
- **Two dotted methods of different lengths:** the Meet Rule refusal now stands beside its reason, that walk reads the receiver as a first parameter. I removed a sentence that repeated a later one. (F-435)
- **Check against the library:**
  - "The program's only one" could mean the program's only operator. The text now says an operator "whose name the program declares only once".
  - It says which runs load a refused pair: those that find a current entry in the cache.
  - The pointer to this paragraph quotes its opening words. (F-269, R-342)

**`library.md`**
- **Conversions into `RR64`:** four number types were missing, and a worker could take the missing `NN32` coercion for a defect and add it. The text now places every number type. It says why `NN32` has no coercion: a call on a `ZZ32` and an `NN32` would tie between `ZZ64` and `RR64`. The same fact in the next bullet is gone. (F-131)
- **`SUM` and `PROD`:** the old words read as if a user group were a number type of the library. The text now says that they fail "at a type that the program declares, such as its own number type". (F-59, R-436)
- **Type aliases:** the old words left open what counts as the same text. The text now says: "Write the component's alias exactly as the api's." (F-550)

**`tests-writing.md`**
- Two nearly equal sentences hid the word "local". The rule for local variables and parameters now covers functional methods and constants together. A second sentence keeps top-level variables off the names of functional methods.

**`revival-changes.md`**
- **Operators that walk loads from the cache:** the text now says which run analyses a component, and what the cache must hold. The sentence on the checker had lost its sense and is reworded.
- **"Beside":** it meant both another overload and another argument. The text now says "another argument or operand of the same call".
- **`f(n, 7)`:** two sentences said that the same call runs two different declarations. The text now says what the rule asks for, then what both paths do.
- **`n SEQV 7`:** two passages seemed to disagree on it. The text now gives today's answer once, under the calls where the numeral takes its default.
- **Other rewording:** the default of a folded constant, the choice between two declarations, and the test for a more specific one are in shorter sentences. One of two functions named `g` is now `h`.

## Left, with the reason

- **The three places of the size check in `revival-changes.md`:** the sentence before them already covers every place, and `compiler.md` has the full list.
- **Whether walk checks a trait's single functional method named by an identifier:** the record does not settle it. I fixed the rest of that flag.
- **Two symbolic operators that one type provides:** the list of departures already says that walk loads them (R-611).
- **An instruction to run such refusal tests with `COLD_CACHE=1`:** it would teach a way to live with R-342. The older sentence that names the option stays as it was.
- **A working form for a sum over a program's own type:** it would be a workaround for R-436.
- **Binding the numeral first, for `x = 0.1`:** it would be a workaround for R-1628.
- **Moving the JUnit rule to `tests-running.md`:** my first task did not change that file. The rule got its own bullet instead.

## Decisions not taken

- **`n SEQV 7`:** the cold reader proposed "Assert no value for it in a test". I stated today's answer instead, and removed the words that called the case unsettled, because a part gives no decision's status. The risk is that a worker builds on `false` before the curator answers review-queue item 713. The alternatives are the cold reader's instruction, or no sentence on this case.

## For the coordinator

- **Defects to plan:** R-342, R-436, R-1628 and R-1642 are the ones behind the flags that asked for a workaround or a clearer effect.
- **The regression quiz's key** quotes titles in "Numbers" that this commit rewords: both paragraphs on a numeral at a call. Cases 4, 14 and 18 need the new words before you commit `key.md`.
- **Orientation text:** no quiz has read the reworded passages. The curator's rule on which value decides is still to be added, once P-46 states it.
- **Still open from my first report:** review-queue item 712's "not before", and the entries on operators and the cache that seem too wide.
---
session 8c721ba2-027c-4ba2-9265-98178d413239 turns 56 cache writes 91507 reads 1995545 output 21001 labels {'ephemeral_1h_input_tokens': 91491, 'ephemeral_5m_input_tokens': 0}
