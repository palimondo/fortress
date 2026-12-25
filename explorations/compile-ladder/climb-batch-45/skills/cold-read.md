# Cold read of fortress-repo, climb batch 45's landing

Base `eaab18b7f`, read at `dc0a59fd6e`. I read as a worker who knows Java and Scala, and nothing of Fortress. I read `SKILL.md` and the seven changed parts whole, and I judge the changed text. I opened no code, no ledger row and no other note.

## What each changed section does for me

**`SKILL.md`, "When you run something" (line 122).** It comes to mind when a build fails strangely after a merge and my hand goes to `ant clean`. I would not clean. I would look for the cause. The cut of the example changes what the last sentence says: see flag 10.

**`SKILL.md`, "Static parameters" (222).** It comes to mind when I write a trait for a container and want Scala's `+T`. I would write the trait invariant. I would not know what `covariant` does if I write it all the same: flag 11.

**`build-and-caches.md`, "After an edit" (65, 75).** It comes to mind when I have deleted or renamed a Java class, or when a merge brought such a deletion. I would run `ant compileAll` and no clean. I would also take the build as proof that nobody uses the class any more: flag 4. The joined table row is clear.

**`compiler.md`, "Before an edit", the two lists of switches (63).** It comes to mind when I add a `Boolean.getBoolean` to turn a pass of the checker off for a trial. I would enter the switch in a list first, and ask whether it changes a kept result. Without the passage I would have met the refusal and searched for it. It is clear.

**`compiler.md`, "Traps of the compiled path".**

- The tuple parameter and `()` (158). It comes to mind when I count the parameters in a descriptor in a stack trace. I would expect more JVM parameters than the source has, or one fewer. Flag 6.
- `atomic`, `try` and `label` in an argument (162). It comes to mind when I write `assert(try ... end, 3, "...")` in a test. I would bind the value first. Flag 2.
- Contravariance (173). It comes to mind when a function of mine that takes a function runs another body compiled than under walk. I would look at this bullet before the dispatch code. Flag 8.
- The two cut traps leave no hole that I noticed.

**`compiler.md`, "The checker's gaps".**

- An overriding method (185). It comes to mind when my object overrides a method of a library trait and the call is refused as ambiguous. I would take the refusal as known, and not look for a mistake in my program. Flag 14.
- The variables of a `where` clause (195). It comes to mind when I give a function a `where [\nat n\]`. I would expect a refusal at the call. Flag 3.

**`compiler.md`, "What the code generator does" (240).** It comes to mind when a coercion prints or raises, and the output stands at an unexpected place. I would ask in which component the numeral stands. It says that the late run is a defect, so I would not rely on it. It is clear. The same matter in `library.md` is not: flag 1.

**`compiler.md`, "Testing an edit here" (299).** It comes to mind when my edited class seems to have no effect. I would give the run a fresh copy of the caches without my component's entries. Flag 7.

**`gate.md`, "The suite on the compiled path" (61).** No moment comes for the new sentence on two programs of one name. I would do nothing because of it. Flag 9.

**`interpreter.md`, "How walk evaluates a program" (27).** It comes to mind when I put `m(self, p: (A, B))` beside `m(self, a: A, b: B)` and walk's choice surprises me. I would not expect the pair to be opened there. Flag 12.

**`library.md`, "The curator's decisions on the library" (27).** It comes to mind when I write a number type of my own in a component that another one imports. I would expect its coercion to run at the first use, and I would build on that. Flag 1.

**`library.md`, "The api and its component" (76, 82).** The order of the types: it comes to mind when I sort an `extends` clause in the `.fss`. I would leave the `.fsi` alone. It is clear. The table's row on a field: it comes to mind when the export check refuses a field that I turned into a getter. I would look for the accessors and not for the field. The end of the row stops me: flag 5.

**`records.md`, `close` (158).** It comes to mind when my fix of the checker has landed and its test is a Scala class. I would close with `none` and then rewrite the row. Flag 15.

**`tests-writing.md`, "A test program" (37).** It comes to mind in the first trait that I write, since Scala and Java let me name a member bare. I would write `self.v`. This is the most useful of the new lines. Flag 13.

## Flags, the weightiest first

**1. `library.md:27`: a defect stands under the curator's decisions.**
"The compiled path computes it before `run()` in the program's own component, and at the component's first use in an imported one."
The heading is "The curator's decisions on the library", and the sentence before cites P-176. So I read the late run as decided, and would assert it in a plain test. `compiler.md:240` calls the same thing a defect (R-1797). The same matter stands in both parts.
Cut it here, with the sentence after it: "When each path runs it: `compiler.md`, 'What the code generator does'."

**2. `compiler.md:162`: "So does one" reads two ways.**
"... fails with a `VerifyError` at class load, unless the arguments fork. So does one as the first argument of a generic call ..."
The verb just before is "fork". So I read that a `label` block as the first argument of a generic call forks too, and is safe. The opposite is meant. It is also open whether forking saves that case, and which of the forms "its value" means. The bullet is a program with conditions in conditions, and its advice is one and the same for all of them.
New text for the whole bullet: "Bind the value of an `atomic`, `try` or `label` block in a statement of its own, and pass the name. As an argument or an operand, such a block can fail with a `VerifyError` at class load (ledger R-322, R-526)."

**3. `compiler.md:195` and `:131` pull apart.**
195: "Without such a constraint they are not, and the checker refuses each call of a function whose parameter type names one (ledger R-1756)."
131: "A call of a function or method whose own clause introduces a `where`-clause variable, as `where [\nat n\]` does, links, but dies at run time" (R-867).
The clause `where [\nat n\]` has no constraint of the form `T extends SomeTrait`. By 195 the checker refuses the call. By 131 it links. I would write the run-time pair of `XXX` tests that 131 sends me to, and the link would fail. In 195, "they are not" leaves out what, and "names one" can mean a constraint or a variable.
Let one of the two places say which calls are refused and which die at run time, and let the other point there. For 195: "Without such a constraint, the checker refuses each call of a function whose parameter type names a `where`-clause variable (ledger R-1756)."

**4. `build-and-caches.md:75`: the claim is larger than what a Java build can show.**
"So it refuses code that still uses a deleted class (F-623). It misses a use of a constant alone ..."
I read "code" as all code, and "alone" as the only thing missed. So I would delete a helper class, see `ant compileAll` pass, and believe that nobody uses it. But `SKILL.md:110` says that a `builtinPrimitive` string or an `import java` in a Fortress file names Java by its text.
New sentence: "So it refuses Java and Scala code that still uses a deleted class, except code that used only a constant of it, whose value javac has copied (F-623)."
The last sentence, on a class file that I put into `build/` myself, may go. Both passages on a trial class send me to a scratch folder (`compiler.md:299`, `:366`).

**5. `library.md:82`: the row on a field parses like a program.**
"A field does not count if it is `private`, or if it has a getter or the modifier `settable` and the api's field does not."
I cannot tell how "or" and "and" group. I cannot tell whether a `var` field may stand for an api field that is not `settable`: the sentence before says that it has a setter, and this one names only the modifier. It is also open whether `var` in the api asks for a setter. I would try forms until the check passes.
New row: "a getter, unless the api's field is `hidden`, and a setter, if it is `settable`. A field of the same name and type gives them, or accessors that are written out. The component gives no accessor that the api's field withholds." If a `var` field is free of the last sentence, say it there in four words, and cut the rest.

**6. `compiler.md:158` and `:243` pull apart.**
158: "A parameter of a declared tuple type is one JVM parameter for each element (F-378)."
243: "A declaration whose only parameter is a tuple takes the tuple's elements as its JVM parameters. Every other place holds a tuple as one boxed object."
For `f(n: ZZ32, p: (ZZ32, ZZ32))`, 158 gives three JVM parameters and 243 gives two. I would misread the descriptor in a `VerifyError`, which is the moment that 158 names. The new sentence on `()` has the same doubt.
Keep the rule at 243, with `()`. Make 158 one sentence: "How a tuple parameter and a `()` parameter look in a `VerifyError`'s descriptor: 'What the code generator does', the roles."

**7. `SKILL.md:194`, `compiler.md:299` and `compiler.md:63`: what the hash covers.**
194 lists what the hash covers, and ends "which of the two libraries the run reads, and the build". It names no switch. 299 now says that the name "holds the build's stamp and the compiler's `-D` switches". 63 says that only the switches of one list can change what the caches keep.
From 194 alone, I would think that a run with my switch takes the entries made without it, and would empty the folder. From 299 I would think that every switch gives new entries.
In 194: "... and the build with the switches that change what the caches keep". In 299: "The hash in an entry's name does not cover such a class (F-589)." That also ends the name that "knows".

**8. `compiler.md:173`: "look here first" has lost its place.**
"If a compiled call of such a function picks another declaration than walk does, look here first. The property ... is true by default ... With it false, the code generator stops at such a declaration."
"Here" was `OverloadSet`, named just before. Now it points at nothing, and the next thing named is a switch. I would try the switch.
New text: "If a compiled call of such a function picks another declaration than walk does, it is this defect: `OverloadSet` passes no variance. The property `fortress.disable.contravariance=false` is no way out, since the code generator then stops at such a declaration."

The rest are small.

**9. `gate.md:61`: a sentence without a moment.**
"So two programs of one name cannot stand on one library's list."
The list names programs of `ProjectFortress/tests/`, one folder, where two files of one name cannot be. "One library's list" also collides with the defined term "one library". And the next sentence, "gives something else there than alone", has now lost what "there" means.
Cut the sentence. Then: "A program whose compile gives something else in that folder than alone shows a defect of the compiler ..."

**10. `SKILL.md:122`: it promises a place that is not there.**
"So a clean build or an emptied folder is right only where this skill gives it."
I would search the parts for `ant clean`, and find it nowhere.
New sentence: "So do not clean the build, and empty a folder only where this skill gives that step."

**11. `SKILL.md:222`: what `covariant` does today.**
"The team's modifier `covariant` ... is future work (P-62). No library trait uses it, and neither path carries it to run time (ledger R-404)."
"Neither path carries it to run time" lets me think that the checker reads it, and that a program can use it with care. "Future work" can be the team's or ours.
New sentence: "Generics are invariant. The team's modifier `covariant` on a trait's static parameter, like Scala's `+T`, is not finished (P-62, ledger R-404): write none."

**12. `interpreter.md:27`: "as declared" stands beside "as expanded".**
"It reads a functional method's parameters beside `self` as declared."
Two sentences before, a varargs parameter is read as expanded. So I cannot tell whether a functional method's varargs parameter is expanded.
New sentence: "In a functional method, a tuple parameter beside `self` stays one parameter."

**13. `tests-writing.md:37`: the exception comes after the rule that it breaks.**
"In the body of a trait or an object, name a getter, a setter, an inherited field, and a trait's own field through a receiver ... An object names its own field as `v`."
I would write the object's own field with `self` as well, or read the last sentence as a duty.
New text: "In the body of an object, its own field can be named bare, as `v`. A getter, a setter, an inherited field and a trait's own field need a receiver, as `self.v`: both paths refuse the bare name (F-638, F-650)."

**14. `compiler.md:185`: "unless" leaves out what happens.**
"If one overrides the others, it chooses that one, unless the overridden method is of a trait that the component imports (ledger R-1760)."
It can refuse the call, or choose another method with no message. I would look for a wrong answer in the second case.
New sentences: "If one overrides the others, it chooses that one. Where the overridden method stands in a trait that the component imports, it refuses the call all the same (ledger R-1760)."

**15. `records.md:158`: "the path of the class".**
I would write the dotted name, or the path of the `.class` file.
New words: "with the path of the class's source file as its reproducer".

## The lint

`skills-lint.py --since eaab18b7f` on the eight parts exits 1, with 11 hits.

- `so_open`, 3: `SKILL.md:122` (flag 10), `build-and-caches.md:75` (flag 4), `gate.md:61` (flag 9).
- `noun_of`, 1: `build-and-caches.md:75`, "a use of" (flag 4).
- `long25`, 7: `compiler.md:63` (30 words), `:159` (30), `:162` (36, flag 2), `:173` (26, flag 8), `:195` (26, flag 3), `:240` (27), and `tests-writing.md:37` (27, flag 13). The sentence at `:159` is an old one that only moved out of a list. Those at `:63` and `:240` read well as they stand.

Count: 15 flags, 8 of weight and 7 small; 11 lint hits.
