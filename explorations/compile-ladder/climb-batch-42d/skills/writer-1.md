I installed the three changed orientation sections and brought the other parts of `fortress-repo` in line with the landing. Both commits are on `main`, not pushed. One planned check did not run: the permission check refused two small walk programs, so one sentence rests on the code and the record (see "For the coordinator").

## Commits

- `911bb66c50`: `revival-changes.md` and its lines of `sources.md`.
- `888bf85109`: `SKILL.md`, `library.md`, `interpreter.md`, `compiler.md`, `tests-writing.md`, and their lines of `sources.md`.

## Sections installed from the orientation

- **Installed:** the opening, "Dispatch and overloading" and "Numbers", word for word. The other four sections did not change.
- **Held:** one line in "Numbers", which said that the rule leaves open a numeral beside values of two different types. The judge found that the curator has settled this. I used the judge's own replacement sentence, which names only `n SEQV 7` as open. No check has read that sentence yet.
- **Lint:** it reports eight hits on the installed text. I kept them, because the task asks for the text word for word. The other parts have no hits.

## Sentences changed

**`library.md`, "The curator's decisions on the library"**
- The text named only `ZZ32` and numerals as converting into `RR64`. It now says: "`ZZ8`, `ZZ16`, `ZZ32`, `NN8`, `NN16` and numerals convert into `RR64` implicitly. `NN32` and `ZZ64` convert into `RR64` only explicitly, by the getter `x.asRR64`." (F-571)
- The text said that the four small integer types convert into no float. They convert "into `QQ` and `RR64`, but not into `RR32`". (F-571)
- The text said that arrays of the four types are plain. It now says: "At these element types, as at the library's other number types, the factories `array1` and `array2` give a `Vector` and a `Matrix`." (F-229, F-571)
- The text limited the `CastError` to an empty or filtered `SUM`. Where the type is "not a number type of the library, such as a user group, a `SUM` or `PROD` ends in `CastError` on both paths, with terms or with none". (F-59, R-436)

**`library.md`, "Designing a change"**
- The text said that the parsed type aliases are compared. It now says: "They compare the text of the two declarations, without expanding a type alias in it. A parenthesis counts, and a name counts as written." (F-550)

**`interpreter.md`, "What walk checks"**
- The text said that a dotted and a functional method of one name load when one body declares both. Both paths now refuse such a type, with the two methods "declared in its own body or inherited". The sentence on the exception is gone. (F-580)
- The text left out what walk checks of a method named by an `opr` parameter. It now adds: "A trait or object with an `opr` static parameter can have a method named by that parameter. If the component makes no instance of the type, walk checks the method beside the component's operators of the same fixity. If it makes one, walk checks the method only when a call runs it (ledger R-1642)." (F-607)
- The text limited one check to generic objects. It now says: "The other is two dotted methods without static parameters of their own, one with one parameter and one with more. Walk refuses an object's own `m(x: Any): String` beside its own `m(a: ZZ32, b: ZZ32): ZZ32`: "fails the Return Type Rule". Beside an inherited `m(a: ZZ32, b: ZZ32)`, the own `m(x: Any)` "fails the Meet Rule". Walk checks a generic object's own pair through the stand-in, over every instance." (F-435)
- The text said that walk checks a repeated name only with an empty cache. It now says: "walk checks the pair, on every run if the name is an identifier. For operators, see the paragraph on the cache, below." (F-269)
- The paragraph on the cache said that walk checks only repeated names, and only when it analyses the library. It now reads as follows, before its unchanged last sentence (F-269, R-342, R-1425 and the gated test `NumberOpenTraitPlusBesideArrayWalk`):

  > Walk checks a program's declarations of a name against the library's where the program declares the name two or more times. It also checks a trait's functional operator that is the program's only one. It loads a single top-level function unchecked (ledger R-1425). Walk checks functions named by identifiers on every run. It refuses two operators that break the Meet Rule or the Return Type Rule only on the run that analyses their component. A run that loads the component from the cache loads them too (ledger R-342). For example, the second run of a program loads two of its own operators that the first run refused. Where one of the two is the library's, every run with a filled cache loads them, also after you delete the program's own entries.

**`compiler.md`**
- "The runtime" left out one refusal of the class loader: "It also refuses one that reads as a value a size that cannot be computed, such as a power at a negative exponent." (F-140)
- "The runtime" had no rule for JUnit tests of tasks: "If N tasks of a JUnit test must run at once on a pool of N threads, fork N - 1 and run one in place. If the test forks all N, a join can block a thread that the last task needs." (F-613)
- "The checker's gaps", "Sizes:", left out three cases: "It checks the condition also where a function is used as a value, as in `app(g[\0\])`. A constructor call counts as its type's use." and "An object's condition holds inside its methods and its coercions." (F-547)

**`tests-writing.md`, the form of a program**
- The text named only functional methods as names to avoid. It adds: "Do not name a local variable or a parameter after a constant of the library, such as `ZZ8_MIN` or `characterControl`." (F-600, R-1235)

**`SKILL.md`**
- "The phases" said that the checker finds no error in the whole library. It now says: "The compiled checker already finds no error in fourteen components of the interpreter's library (`references/library.md`, "Designing a change")." and "The checker still refuses `Map`, `QuickSort` and `Set`." (R-1649, R-1660, R-1466)
- "Fortress as a language": I restored the lost line break before "Traits and objects".

## Lines of the data that needed no edit

- **Already true:**
  - "One type must not have a dotted and a functional method of the same name."
  - The size-condition sentence in `revival-changes.md`. The sentence before it covers a function used as a value, and `compiler.md` has the detail.
  - The sentence that a method takes a left-out parameter type from the abstract declaration.
  - The rule on `FORTRESS_CACHES` in `worktrees.md`.
  - The `touch` rules in `build-and-caches.md`.
- **No sentence added:** the library-edit bullet on a dotted method with wider parameter types is true as it stands. R-1650 and R-1652 hold the case where `override` does not help.
- **The curator's changed decisions:** only the one on `SUM` and `PROD` touched the skill, in the `library.md` sentence above.
- I could place every line of the data.

## Decisions not taken

- **The numeral sentence in `SKILL.md`** leaves out the rule for a numeral beside a typed value. The judge offers new words. The landing's list does not name the sentence, and review-queue item 712 says that it changes only with the rung. The alternative is to install the judge's words now.
- **The workaround for the failing `SUM`** (a `seq` loop from the type's `zero`) stays only in R-436, because a defect is fixed and not taught. The alternative is to state it in `library.md`.
- **Three passages that the admission report sends to the skill writer** are not in the landing's list, so I left them:
  - `library.md`: an operator declared between two number types changes the type that its numerals take (F-599).
  - `build-and-caches.md`: nothing fills `environment_cache/` (F-591).
  - `compiler.md`: the numeral defect R-1628.

## For the coordinator

- **Review-queue item 712 conflicts with the install.** It says that three paragraphs of "Numbers" change with the numeral's rung, "not before". The judge left that decision to you before the install, but this task told me to install. If you disagree, revert the "Numbers" part of `911bb66c50`. If you agree, correct item 712's line on the skill.
- **The record seems too wide on operators.** F-269, R-342, R-1425 and F-486 tie walk's refusal of operators to an uncached run.
  - By my reading of the code, a top-level operator more specific than a functional method is refused on every run, where walk checks the pair at all.
  - The admission's runs saw this inside one component. Beside the library's method, nobody has run it.
  - I worded the skill to claim nothing about that case. My unrun probe is `/tmp/claude-0/s/042326516224/scratchpad/probe/run.sh`.
- **F-269 and F-429 disagree with a gated test.** They say that a single declaration of a library operator's name is not checked. `NumberOpenTraitPlusBesideArrayWalk` expects a refusal for a trait's single `+`.
- **Rows whose traps the skill does not state:** R-1647, R-1650 and R-1652.
- **P-46** still lacks the curator's words on which value decides. The orientation needs that sentence once P-46 has it.
- **F-613** can lose its rule of work, since `compiler.md` now states it.
- **About how agents work:** the point on a new case in a family file that no compiled suite runs is yours to place.
- **Other skills:** a short search of the `coordinator` and `cloud-container` skills for the main changed points found no sentence to change.
---
session 8c721ba2-027c-4ba2-9265-98178d413239 turns 118 cache writes 211383 reads 2975715 output 32899 labels {'ephemeral_1h_input_tokens': 211343, 'ephemeral_5m_input_tokens': 0}
