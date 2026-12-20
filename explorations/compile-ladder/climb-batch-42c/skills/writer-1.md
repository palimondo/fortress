I brought the `fortress-repo` skill in line with climb batch 42c's landing in two commits. The lint passes on every file I changed. I did not push.

## Commits

- `08524dec0f` "fortress-repo: climb batch 42c's landing, the orientation's update installed": `revival-changes.md` and its lines in `sources.md`.
- `e07a973351` "fortress-repo: climb batch 42c's landing, the parts brought in line": seven other files and their lines in `sources.md`.

## The orientation's sections

- **Installed:** the opening, "Dispatch and overloading", "Traits and objects", "Static parameters, `where` clauses and sizes" and "Numbers".
  - The main change is in "Numbers". The text said that seven number types are value objects. Rung I added four more. It now says that every built-in number type but `QQ` is a value object.
  - The other changes are the fix round's eleven smaller changes.
- **Held:** "Reductions and comprehensions" keeps its old text. The judge held it because the fix round cut one of the places where the two paths sum differently (R-1008).
- **"Implementation limits"** was not changed.
- **Size:** 21,463 bytes before, 21,730 after.

**A conflict in the task:** the task says to copy the sections "word for word", but the lint flagged four of the installed lines. The judgement's conditions of the install ask for these to be reworded, so I reworded them without changing their meaning:
- `:3`: "the curator's decision" became "the decision of the curator".
- `:32`: "So test" became "Test".
- `:66`: the pointer became a sentence of its own.
- `:73`: the long list item was split: "The checker checks it at the call, and walk at each instance."

`sources.md` has a new section, "Climb batch 42c's update, 2026-12-20". It leaves out the line for the held change. It says that its first line replaces the old "seven value objects" lines from batches 31b and 33b, which stay as history.

## Sentences changed

**`SKILL.md`**
- "Numbers are siblings": the list of sibling types left out `ZZ8`, `ZZ16`, `NN8` and `NN16`. It now names all twelve types (F-131, F-571).
- "Functional methods": the rule against a dotted and a functional method of one name is kept. I added: "Both paths still load such a pair that one body declares (ledger R-1516)." (F-580)

**`interpreter.md`**
- The bullet in walk's load-check list was wrong: walk's load check no longer refuses a dotted and a functional method of one name. Name binding refuses the pair on both paths, where the two come from different bodies and one is inherited. I moved the sentence to the paragraph on the disambiguator. I also took the message from the code (`ExprDisambiguator.scala:1130`) and added that a pair declared in one body loads (F-580).
- "It accepts them if `comprises` clauses cover the overlap" became: declarations below both cover the overlap, with `comprises` clauses read, and a generic declaration without a `where` clause covers by its bounds (F-27).
- Dotted methods: the text named only an object. It now says "an object, or a trait without static parameters". It also says that the type's own methods are typed from the declarations that they implement (F-435).
- "Walk checks no other pair of lists of different lengths" was false. The text now names the two other pairs: two top-level functions, one with one parameter and one with more, with an example; and a generic object's own dotted methods (F-27, F-435).
- The stand-in passage: through the stand-in, walk now checks a generic object's own dotted methods over every instance (F-435).
- "Natives": the four small integer types are carried in `int`. I checked this in `StaticNativeApp.java:63`.

**`compiler.md`**
- "Natives": six transfer helpers for three types became fourteen helpers for seven types. The line citations are now `NamingCzar.java:390-401` and `:507-521`. The data said `:505-521`; the code has the method at `:507` (F-308).
- "Overloads:": added that at a dotted call with a tie, an `override` decides the call; otherwise the checker refuses it with 'Ambiguous method invocation' (F-408).
- "Sizes:": the checker now checks a condition at a type's use, at a coercion and at a call, whether the call infers or writes its static arguments. A constructor's written call counts as its type's use. The text taught R-1539, which is now fixed. I replaced those sentences with the refusal and its message (F-547).
- Count stage time: "80 to 180 seconds" became "80 to 240 seconds" (F-240, and the batch 42c review: 188 s and 236 s).

**`library.md`**
- New bullet under "The curator's decisions on the library", for the four small integer types. The orientation's admission names this section as their home. The bullet says:
  - each coerces into each integer type that holds its every value, and into `QQ`, but into no float;
  - the checked getters run among all nine integer types;
  - they have no low-bits function, so write a `bitsAs` getter;
  - `array1` and `array2` give a plain array at them.

  Sources: F-571, F-331, and `FortressBuiltin.fsi`.
- Type aliases: "compare its name, static parameters and expanded type" was wrong. They are now compared as written, by their text, with the example from F-550.

**Other parts**
- `tests-writing.md`: the example named a file that was promoted and is gone. It now names `XXXOverloadedFnValueCaptured.test` and `OverloadedFnValueCapturedLink.test`. I checked that both files exist and that the pair has the documented form.
- `tests-running.md`: `ant testFast` takes "about 13 to 32 minutes, by the machine", not 13 to 19. It took 31 min 15 s and 28 min 50 s at this batch's gates.
- `gate.md`: step 7 takes "about 30 to 65 minutes, by the machine", not 30 to 40. It took about 54 and 63 minutes.

## Lines left unchanged or unplaced

- **C147 (`revival-changes.md:103`, the getters):** I left it. The admission and the judge read the list as short, not false. Its true claim went into `library.md`, the home the admission names.
- **C150's R-1587 and R-1588, and C158's R-1568:** these are open ledger rows with no sentence in the skill, so I added none (P-180).
- **C163 (`ant testSpecData` after an edit of walk's load check):** this is a proposed rule for the coordinator to judge, so I left it.
- **C164 (the step-7 import rule):** this is the workaround of row R-1594, so I added no sentence.
- **C169 (`gate.md`, "When to run it"):** the sentence still states the current rule. The proposed change waits on C168.
- **Changed decisions (P-44, P-47, P-76, P-173 and P-202 to P-206):** no sentence in the skill rests on their old words, so nothing changed.

## Choices and decisions not taken

- **SKILL.md's "A wider type declares a `coerce` from each narrower one":** I kept it. An alternative is "from each narrower one whose every value it holds", which F-131 states. It matters for `NN16` against `ZZ8`.
- **The new `library.md` bullet says "into no float: write `x.asRR64`".** This could be read as a workaround for R-1565, which is contested and waits on the curator. The alternative is to cut the clause.
- **The fourth `where` form at `:73`:** I kept the install's "at the call". F-547 also names a type's use and every coercion. The judge offered wording for this, but it changes the sentence's meaning, so it is for the coordinator.

## For the coordinator

- **C162:** `cloud-container/references/stops.md:59` says "Check-ins keep the session busy across a long run". This run's three stops say otherwise. That sentence is in another skill, so I did not change it.
- **C165, C166–C182, C127–C129:** these concern the held list, the batch script and how agents work.
- **Judgement condition 6:** the modified `regression/key.md` is still not committed. I did not touch it.
- **Data fault:** the data gives `NamingCzar.java:505-521`; the code has `:507-521`.
---
session 52c00052-0257-4c90-b106-8c3ced6115b1 turns 108 cache writes 176048 reads 9286866 output 36392 labels {'ephemeral_1h_input_tokens': 175912, 'ephemeral_5m_input_tokens': 0}
