# Cold read: fortress-repo, climb batch 42 (base d581c06e0)

Skill: `fortress-repo`, read as a worker new to the repository. Parts read: `SKILL.md`, and the changed parts `build-and-caches.md`, `compiler.md`, `interpreter.md`, `library.md`, `revival-changes.md` and `tests-writing.md`. The diff from d581c06e0 to HEAD (ef5719f981) also touches `references/sources.md`. The task does not name it, so I did not read it.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py --since d581c06e0 .claude/skills/fortress-repo/SKILL.md .claude/skills/fortress-repo/references/build-and-caches.md .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/interpreter.md .claude/skills/fortress-repo/references/library.md .claude/skills/fortress-repo/references/revival-changes.md .claude/skills/fortress-repo/references/tests-writing.md

Output: none. Exit code 0. No lint hits.

## 2. What I would do differently, section by section

- `SKILL.md`, "The phases" (line 72): I know that a phase expands type aliases before the checker, on both paths, in `compiler/TypeAliasExpander.java`. I would look there for an alias defect. I could not find the phase's name in the code (flag S1).
- `build-and-caches.md`, "Symptoms of a skipped step" (line 133): I would read a `NoSuchMethodError` on `coerce✎ZZ` as a skipped library step. I would not know whether `✎` is in the printed name (flag B1).
- `compiler.md`, "What the compiled path cannot compile yet" (line 92): I know that the code generator keeps a trait's or object's size conditions in the template, for the class loader. I would not know what a size condition is (flag C1).
- `compiler.md`, "What the code generator does" (line 102): I would expect class files at version 69 and a `VerifyError` at load for a bad frame, with no fall-back. I would compute frames with `ManglingClassWriter` or `CodeGenClassWriter`, not a plain ASM `ClassWriter`. I would keep `static final` off a field that a method other than `<clinit>` writes. I would have to search for the frame registry and for `CodeGenClassWriter` (flags C2 to C5).
- `compiler.md`, "The runtime" (line 108): I would expect a `java.lang.Error` from the class loader for a size outside its kind or a failed size condition. I would not know its message (flag C6).
- `compiler.md`, "The checker's gaps", the `where` bullet (line 177): I would expect the class loader to check a type's size conditions at each instance. I could not tell what "its trait constraints" means (flag C7).
- `compiler.md`, "The checker's gaps", "Sizes:" (line 193): I would expect the checker to check size conditions at an inferred call, a type's use and a coercion, and not at a call with written static arguments. I would write ASCII `<=` and `>=`. I could not tell what "a clause around it" is, what happens at a written call, or what "bracketed" allows (flags C9 to C14).
- `compiler.md`, "Running" (lines 216-217): I would compare two trees' jars byte by byte with no path rewrite. I would not know what to pass to `jarcmp_norm.py` as FROM and TO (flag C15).
- `interpreter.md`, "What walk checks" (lines 72-122): I would expect walk to refuse an object's own wider dotted method beside an inherited one, a type with a functional and a dotted method of one name, a generic one-parameter function beside a two-parameter one when the Return Type Rule fails, and an api type alias that the component does not match. I would expect walk to drop a member whose size condition fails at an instance. The list of pairs now contradicts itself, and I could not tell which check and which message apply to the new pairs (flags I1 to I10).
- `library.md`, "Designing a change" (line 53): I would match an api's type alias with a component alias of the same name, static parameters and type. I would not know how walk reports a mismatch (flag L1).
- `revival-changes.md`, "Static parameters, `where` clauses and sizes" (lines 68-79): I would expect size conditions to be built, and walk's silent defect to cover only `T extends SomeTrait` constraints at a dotted call. I could not tell who checks a size condition, or when (flag R1).
- `tests-writing.md`, "Where a test goes" (line 51): I would give each refused pair its own name in a refusal test. I could not tell what "name ... in the key" asks (flag T1).
- `tests-writing.md`, the `.test` keys (line 61): I would double a regular expression's backslash. I would not double the backslashes of a static argument in a `*_contains` key, and that key would never match (flag T2).

The second question: I found no repair history in the changed text. The change removed the old version-50 and fall-back history from `compiler.md` line 102, and the old same-length paths from line 216.

## 3. The flags

### `SKILL.md`

**S1.** Line 72. "Expand each type alias into the type that it stands for (`compiler/TypeAliasExpander.java`)."
- Kind: a gotcha that the passage leaves out. The change makes `compiler.md` line 15 incomplete.
- Problem: `compiler.md` line 15 lists the phases' names in the code, and none of them is the alias expansion. A worker who looks for phase 5 in `PhaseOrder.java` must search.
- Confidence: low.
- Fix: restate. Name the phase in the code that runs the expander, as "(`compiler/TypeAliasExpander.java`, in the phase <NAME>)". If it is a phase of its own, add its name to `compiler.md` line 15.

### `references/build-and-caches.md`

**B1.** Line 133. "Examples: `fortress.CompilerBuiltin.println`, `coerce✎ZZ`, `fortress/CompilerLibrary$GeneratorZZ32`."
- Kind: a term not defined where it is used.
- Problem: `✎` reads as an editor's mark or a placeholder. A worker does not know whether to search the error for that character.
- Confidence: medium.
- Fix: restate. "Examples: `fortress.CompilerBuiltin.println`, `coerce✎ZZ` (the JVM prints the `✎` as part of the name), `fortress/CompilerLibrary$GeneratorZZ32`."

### `references/compiler.md`

**C1.** Line 92. "It emits nothing for the clause but a trait's or object's size conditions, which it writes into the template for the class loader."
- Kind: a term not defined where it is used.
- Problem: "size condition" appears here, at lines 108, 177 and 193, and in `interpreter.md` and `revival-changes.md`, and no part defines it or shows one. A worker new to Fortress cannot tell a size condition from a size equation, or write one.
- Confidence: high.
- Fix: define the term at its first use in each part, with an example, as "A size condition is a `where`-clause constraint that compares sizes, as `n <= 4` in `where { n <= 4 }`. A size equation states two sizes equal, as `m = n + 1`." The writer must confirm the syntax. Then restate the sentence: "It emits nothing for the clause, except that it writes a trait's or object's size conditions into the template. The class loader checks them."

**C2.** Line 102. "ASM computes its stack-map frames from one registry of class headers, which loads no class (F-521)."
- Kind: a term not defined where it is used.
- Problem: a worker who must fix a frame cannot find "one registry of class headers" without a search.
- Confidence: medium.
- Fix: restate with the class and its file: "ASM computes its stack-map frames from the class headers in `<Class>` (`<path>`), which loads no class (F-521)."

**C3.** Line 102. "To compute frames in a writer of the compiled path, use a `ManglingClassWriter` or a `CodeGenClassWriter`."
- Kind: a gotcha that the passage leaves out.
- Problem: the part gives the file of `ManglingClassWriter` later in the bullet, but not the file of `CodeGenClassWriter`, or when to choose which.
- Confidence: low.
- Fix: restate. "To compute frames in a writer of the compiled path, use a `ManglingClassWriter` (`compiler/codegen/ManglingClassWriter.java`) or a `CodeGenClassWriter` (`<path>`)." Add which one serves which writer if it matters.

**C4.** Line 102. "A plain ASM `ClassWriter` with `COMPUTE_FRAMES` loads classes to answer a common supertype."
- Kind: a gotcha that the passage leaves out.
- Problem: the sentence states a fact, not a rule, and not what fails. A worker cannot tell whether the load is a hazard or only slow.
- Confidence: low.
- Fix: restate. "Do not use a plain ASM `ClassWriter` with `COMPUTE_FRAMES`. It loads classes to answer a common supertype, and <what fails>."

**C5.** Line 102. "Put a value that a method other than `<clinit>` fills in a field that is not `static final`: from version 53, the JVM refuses that write."
- Kind: a sentence that reads two ways, and a gotcha.
- Problem: "fills in a field" reads as the phrasal verb "fill in". The sentence does not name the error that the worker will see, so a worker who meets it cannot connect it to this rule.
- Confidence: medium.
- Fix: restate. "Declare a field `static final` only if `<clinit>` alone writes it. From class-file version 53, the JVM refuses a write to a `static final` field from any other method, with `IllegalAccessError`." The writer must confirm the error's name.

**C6.** Line 108. "It refuses, with a `java.lang.Error`, an instance whose size is outside its kind or whose type's size condition fails."
- Kind: a gotcha that the passage leaves out.
- Problem: many failures are a `java.lang.Error`. A worker cannot recognise this refusal without its message, and does not know how a test asserts it.
- Confidence: low.
- Fix: restate with the message. "... fails, with a `java.lang.Error` whose message contains '<text>'. A test of such a refusal sets `run_exits_nonzero=true` (`tests-writing.md`)." The writer must confirm the key.

**C7.** Line 177. "Only the checker reads its trait constraints."
- Kind: a sentence that reads two ways.
- Problem: "its trait constraints" reads as "the trait's constraints" or as "its constraints of the form `T extends SomeTrait`". The change also dropped "the compiled code does not check it", so a worker cannot tell what the compiled code checks.
- Confidence: medium.
- Fix: restate. "Only the checker checks its constraints of the form `T extends SomeTrait`. The compiled code does not."

**C8.** Line 177. "The class loader also decides its size conditions where it makes the instance's class."
- Kind: a break of the register: one word for one thing.
- Problem: the part says "checks" for a constraint everywhere else. "Decides" can read as "chooses". "Where" stands for "when".
- Confidence: medium.
- Fix: restate. "The class loader also checks its size conditions when it makes the class of an instance (\"The runtime\")." Make the same change at line 193, at `revival-changes.md` line 73 and at `interpreter.md` line 122.

**C9.** Line 193. "The checker decides a size condition or equation in three places: a call that infers its static arguments, a type's use and a coercion."
- Kind: a break of the register: one word for one thing (as C8).
- Problem: as C8.
- Confidence: low.
- Fix: restate. "The checker checks a size condition or equation in three places: ..."

**C10.** Line 193. "At a call or a coercion, a condition on sizes that are not numerals passes only where a clause around it states it too."
- Kind: a coined phrase in place of a plain one.
- Problem: a worker cannot tell what "a clause around it" is: the enclosing function's `where` clause, the enclosing trait's, or any of them.
- Confidence: medium.
- Fix: restate. "At a call or a coercion, a condition on sizes that are not numerals, such as the enclosing function's static parameters, passes only where the `where` clause of an enclosing declaration states the same condition."

**C11.** Line 193. "At a type's use, it leaves such a condition to the instance."
- Kind: a coined phrase, and a thing as the subject of a verb of agency.
- Problem: an instance does not act. A worker cannot tell who checks the condition, or when.
- Confidence: medium.
- Fix: restate. "At a type's use, the checker does not check such a condition. The class loader checks it when it makes the class of the instance, and walk when it makes the instance."

**C12.** Line 193. "It does not decide a call whose static arguments are written (ledger R-1539)."
- Kind: a gotcha that the passage leaves out.
- Problem: the sentence does not say what then happens. A worker cannot tell whether the checker accepts such a call when its condition fails, or refuses it.
- Confidence: medium.
- Fix: restate with the outcome. "At a call whose static arguments are written, as `f[\5\](x)`, the checker does not check the size condition, and accepts the call where the condition fails (ledger R-1539)." The writer must confirm the outcome.

**C13.** Line 193. "The overloading check reads no size condition."
- Kind: a gotcha that the passage leaves out.
- Problem: the consequence is not stated. A worker cannot tell whether two overloads that differ only in a size condition are refused as duplicates.
- Confidence: low.
- Fix: restate with the consequence. "The overloading check reads no size condition, so <two overloads that differ only in a size condition are ...>."

**C14.** Line 193. "In a `where` clause, the ASCII `<=` and `>=` parse, and a size's exponent can be any bracketed size."
- Kind: a term not defined where it is used.
- Problem: "bracketed" does not say which brackets. Fortress has `[\ \]`, `[ ]` and `( )`.
- Confidence: low.
- Fix: restate with an example. "... and a size's exponent can be any size in parentheses, as `2^(n+1)`." The writer must confirm the form.

**C15.** Lines 216-217. "A class holds no tree's path, and you can compare the classes of two trees' jars byte by byte." and "Run it as `python3 jarcmp_norm.py DIR_A DIR_B FROM TO`. It replaces the bytes FROM with TO in the classes of the jars under `DIR_A`."
- Kind: a gotcha that the change makes.
- Problem: the replacement had one purpose, the tree's path, and line 216 now says that a class holds no path. A worker does not know what to pass as FROM and TO.
- Confidence: medium.
- Fix: restate line 217. "`jarcmp_norm.py` does the comparison. ... Run it as `python3 jarcmp_norm.py DIR_A DIR_B FROM TO`, with one string as both FROM and TO: no path needs replacing." The writer must confirm that the script accepts that. Or drop FROM and TO from the description if the script no longer needs them.

### `references/interpreter.md`

**I1.** Line 72. "For a pair with a varargs parameter, it can also be "fails because of ambiguity in overlapping rest (...) parameters"."
- Kind: a sentence that reads two ways.
- Problem: "can also be" does not say when. A worker who writes a `load_exception_contains` key for a varargs pair cannot tell which of three messages to match: this one, the two of the team's check, or the count message of line 74.
- Confidence: low.
- Fix: restate with the case. "For a pair with a varargs parameter whose <case>, the message is "fails because of ambiguity in overlapping rest (...) parameters"."

**I2.** Line 74. "a pair whose parameter lists differ in length, only where one of them has a varargs parameter. ... Walk checks one other pair of lists of different lengths. One is a function with static parameters of its own and one parameter of a type parameter's type. The other has no static parameters and two or more parameters. Walk reads the generic one at its instance at their tuple, by the three rules."
- Kind: a sentence that reads two ways.
- Problem: the bullet says "only where one of them has a varargs parameter" and then adds a second pair. The list's lead-in says that walk keeps the team's check for these pairs, but this pair goes "by the three rules", the revival's check. A worker cannot tell which check, and which messages, apply.
- Confidence: high.
- Fix: restate. Keep the bullet as "a pair whose parameter lists differ in length, where one of them has a varargs parameter. Walk compares two varargs declarations at their expansions to the fewest arguments that both take, and to one more. The message gives the count: "at their expansions to 0 arguments"." Move the generic pair to the paragraph above, after the sentence on the three rules: "The three rules also reach one pair of lists of different lengths: a function with static parameters of its own and one parameter of a type parameter's type, as `f[\T\](x: T)`, beside a function without static parameters and with two or more parameters. Walk checks the generic one at the instance where `T` is the tuple of the other's parameter types. For example, it refuses `f[\T\](x: T): Box[\T\]` beside `f(a: ZZ32, b: ZZ32): Box[\ZZ32\]`: "fails the Return Type Rule"."

**I3.** Line 74. "Walk reads the generic one at its instance at their tuple, by the three rules."
- Kind: a coined phrase in place of a plain one.
- Problem: "its instance at their tuple" does not say that `T` becomes the tuple of the other's parameter types, as `(ZZ32, ZZ32)`.
- Confidence: medium.
- Fix: restate as in I2.

**I4.** Line 75. "a pair that is neither two generic declarations, a generic one beside a declaration without static parameters, nor two dotted methods of an object. Walk compares an object's dotted methods with their receivers, the types that declare them, as the Meet Rule for Dotted Methods does."
- Kind: a term not defined where it is used, and a thing as the subject of a verb of agency.
- Problem: no part defines "the Meet Rule for Dotted Methods". The rule "does" an action. The dotted-method check sits in the list of pairs that keep the team's check, though the example gives the revival's message.
- Confidence: medium.
- Fix: restate. Keep the bullet as "a pair that is none of these: two generic declarations, a generic one beside a declaration without static parameters, two dotted methods of an object." Move the rest to the paragraph above: "Walk checks two dotted methods of one name that an object declares or inherits by the Meet Rule, with each method's receiver, the type that declares it, as an extra first parameter. It refuses an object's own `m(x: Any)` beside an inherited `m(x: ZZ32)`: "fails the Meet Rule"."

**I5.** Line 75. "It loads a subtrait's `m(xs: ZZ32...)` beside an inherited `m(x: ZZ32, y: ZZ32)`;"
- Kind: a gotcha that the passage leaves out.
- Problem: a worker cannot tell why walk loads the pair: a trait's pair keeps the team's check, or the varargs pair passes, or walk misses a refusal. It also cannot tell what walk does when an object extends that subtrait and so holds both methods.
- Confidence: medium.
- Fix: restate with the reason, and say whether the load is correct or a defect with its ledger row. Say what walk does for an object below the subtrait.

**I6.** Line 112. "gives an object its own dotted method wider than an inherited one of its name, without `override` or a declaration at their meet;"
- Kind: a sentence that reads two ways.
- Problem: "wider" can read as the return type or the parameter types.
- Confidence: low.
- Fix: restate. "gives an object its own dotted method whose parameter types are wider than those of an inherited method of its name, without `override` or a declaration at their meet;"

**I7.** Line 120. "Walk compares no component with the apis that it exports, but for their type aliases. Both paths compare those before the checker. So a component that leaves out an api member, or declares it at another header, loads and runs under walk."
- Kind: a sentence that reads two ways, and a gotcha that the change makes.
- Problem: "but for" reads as "except for" or as a contrast. The "So" sentence now holds for every api member except a type alias. A worker who leaves out an api's type alias would expect walk to load the component.
- Confidence: high.
- Fix: restate. "Walk compares a component with the apis that it exports only at their type aliases. Both paths compare the aliases before the checker (`library.md`, "Designing a change"). So a component that leaves out an api member other than a type alias, or declares it at another header, loads and runs under walk."

**I8.** Line 120. "Both paths compare those before the checker."
- Kind: a gotcha that the passage leaves out.
- Problem: no part gives the message of an alias mismatch. A worker cannot write the `load_exception_contains` key or the `compile_err_contains` key for it.
- Confidence: low.
- Fix: restate with the message: "... before the checker, and refuse a mismatch with '<message>'."

**I9.** Line 122. "Walk decides a size condition of a `where` clause at each instance. It forms no member whose condition fails at that instance. A call there of such an inherited functional method fails as if no declaration matched."
- Kind: a coined phrase, one word for one thing (as C8), and a gotcha.
- Problem: "forms no member" is coined. "There" has no place to refer to. "Such an inherited" does not say why the method is inherited. The passage does not say what walk does when the type's own size condition fails, while `compiler.md` line 108 says that the class loader refuses that instance with a `java.lang.Error`. It does not give the message of the failed call. A worker who writes a test for both paths cannot predict walk.
- Confidence: medium.
- Fix: restate. "When walk makes an instance of a generic type, it checks at that instance the size conditions of the `where` clauses of the type's members. The instance has no member whose condition fails. A call of such a functional method on the instance fails with '<message>', as when no declaration matches. Where the type's own size condition fails, walk <outcome>."

**I10.** Line 74. "The message names the count: "at their expansions to 0 arguments"."
- Kind: a break of the register: a thing as the subject of a verb of agency.
- Problem: a message does not name. The sentence reads well enough, so this is a small break.
- Confidence: low.
- Fix: restate. "The message gives the count: ..."

### `references/library.md`

**L1.** Line 53. "A type alias: by a component alias of its name, static parameters and type, compared after expansion. Both paths make this comparison, before the checker."
- Kind: a sentence that reads two ways, and a gotcha.
- Problem: the entry sits in the list of the compiled checker's export check, but the comparison runs before the checker, on both paths. The steps below it name only compiled steps, and line 55 says that each entry of the check's error names a trait or object. A worker cannot tell how walk reports an alias mismatch, or with what message.
- Confidence: medium.
- Fix: delete the entry from the list, and add after the list: "Before the checker, walk and `fortress compile` both compare each type alias of an api with the component's alias of its name, static parameters and type, after each alias is expanded. A mismatch stops the run or the compile: '<message>'."

### `references/revival-changes.md`

**R1.** Line 73. "a size condition or equation, decided wherever its sizes are numerals."
- Kind: a term not defined where it is used, and a sentence that reads two ways.
- Problem: no part defines "size condition" (C1). The passive has no agent, so a worker cannot tell whether the checker, the class loader or walk acts, or when. "Its sizes are numerals" reads as "written as numerals in the clause" or as "numerals once the static arguments are known".
- Confidence: high.
- Fix: restate. "a size condition or equation on static parameters, as `where { n <= 4 }`. The checker checks it at a call, at a type's use and at a coercion, where its sizes are numerals once the static arguments are known. The class loader and walk check a type's size conditions at each instance (`compiler.md`, "The checker's gaps", "Sizes:")." The writer must confirm the example.

**R2.** Lines 71 and 73. "a function's or method's condition on its own static parameters, or a method's on its trait's, checked at the call;" beside the new "a size condition or equation".
- Kind: a sentence that reads two ways. The change makes the second bullet overlap the fourth.
- Problem: a function's size condition on its own static parameters fits both bullets. A worker cannot tell which form, and so which rule, governs it.
- Confidence: low.
- Fix: restate the second bullet. "a function's or method's `T extends SomeTrait` constraint on its own static parameters, or a method's on its trait's, checked at the call;"

### `references/tests-writing.md`

**T1.** Line 51. "Walk stops at the first declared name whose overloads break a rule. Within one name, it stops at the pair that its own order finds first. In a program with several refused pairs, give each pair a name of its own, and name the first declared pair in the key."
- Kind: a sentence that reads two ways.
- Problem: "name the first declared pair in the key" reads as "put the function's name in the key" or as "match that pair's message". "First declared" does not say in what order: the source text, or across components.
- Confidence: medium.
- Fix: restate. "In a program with several refused pairs, give each pair a name of its own. In `load_exception_contains`, match the refusal of the pair whose name comes first in the source text."

**T2.** Line 61. "A `.test` file is a Java property file, so write a regular expression's backslash twice: `has 4 errors\\.` reads as `has 4 errors\.`."
- Kind: a gotcha that the passage leaves out.
- Problem: a Java property file drops the backslash of every value, not only of a regular expression. A worker who quotes a static argument in a `*_contains` key, as `load_exception_contains=BoxT[\Any\]`, gets `BoxT[Any]`, and the key never matches.
- Confidence: high.
- Fix: restate. "A `.test` file is a Java property file, so write every backslash of a value twice: `has 4 errors\\.` reads as `has 4 errors\.`, and `BoxT[\\Any\\]` reads as `BoxT[\Any\]`."

**T3.** Line 61. "a regular expression's backslash"
- Kind: a term not defined where it is used.
- Problem: the part does not say which check takes a regular expression. A worker can guess `matches`, but must check.
- Confidence: low.
- Fix: restate, with T2: "... A `matches` check takes a regular expression."

## 4. The undefined terms

- size condition, size equation: `compiler.md` line 92 (also `revival-changes.md` line 73, `interpreter.md` line 122).
- `✎` in `coerce✎ZZ`: `build-and-caches.md` line 133.
- one registry of class headers: `compiler.md` line 102.
- `CodeGenClassWriter` (its file): `compiler.md` line 102.
- trait constraints: `compiler.md` line 177.
- a clause around it: `compiler.md` line 193.
- bracketed size: `compiler.md` line 193.
- its instance at their tuple: `interpreter.md` line 74.
- Meet Rule for Dotted Methods: `interpreter.md` line 75.
- forms no member: `interpreter.md` line 122.
- a regular expression (which key takes one): `tests-writing.md` line 61.

## 5. The gotchas

- A worker quotes a static argument, as `[\Any\]`, in a `*_contains` key with single backslashes, and the key never matches: `tests-writing.md` line 61 (T2).
- A worker leaves out an api's type alias and expects walk to load the component: `interpreter.md` line 120 (I7).
- A worker does not know what to pass to `jarcmp_norm.py` as FROM and TO: `compiler.md` line 217 (C15).
- A worker cannot tell whether the checker accepts a call with written static arguments that breaks a size condition: `compiler.md` line 193 (C12).
- A worker cannot predict what walk does when a type's own size condition fails at an instance, while the compiled path raises a `java.lang.Error`: `interpreter.md` line 122 (I9).
- A worker cannot tell whether walk's load of a subtrait's varargs method beside an inherited two-parameter method is correct, or what happens for an object below it: `interpreter.md` line 75 (I5).
- A worker cannot tell which check and message apply to a generic one-parameter function beside a two-parameter one: `interpreter.md` line 74 (I2).
- A worker does not connect an `IllegalAccessError` to a `static final` field written outside `<clinit>`: `compiler.md` line 102 (C5).
- A worker cannot tell how walk reports an alias mismatch, or with what message: `library.md` line 53 and `interpreter.md` line 120 (L1, I8).
- A worker cannot tell whether a plain ASM `ClassWriter` fails or is only slow: `compiler.md` line 102 (C4).
- A worker cannot recognise the class loader's size refusal without its message: `compiler.md` line 108 (C6).
- A worker cannot tell whether two overloads that differ only in a size condition are refused: `compiler.md` line 193 (C13).
- A worker cannot map phase 5 to a phase name in `PhaseOrder.java`: `SKILL.md` line 72 (S1).

## 6. The count

- Flags: 33. High: 5 (C1, I2, I7, R1, T2). Medium: 15 (B1, C2, C5, C7, C8, C10, C11, C12, C15, I3, I4, I5, I9, L1, T1). Low: 13 (S1, C3, C4, C6, C9, C13, C14, I1, I6, I8, I10, R2, T3).
- Lint hits: 0.
