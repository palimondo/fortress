# Cold read: fortress-repo, base fa091c673

Skill: `fortress-repo`, read as a worker new to the repository. Base: `fa091c673`. HEAD: `c98d995025`. Parts judged: `references/compiler.md`, `references/tests-writing.md`, `references/worktrees.md`.

`references/sources.md` also changed between the base and HEAD. The task does not name it, so this read does not judge it.

## 1. The lint's output

Command, from `/home/user/fortress`:

    python3 explorations/coordinator/tools/skills-lint.py .claude/skills/fortress-repo/references/compiler.md .claude/skills/fortress-repo/references/tests-writing.md .claude/skills/fortress-repo/references/worktrees.md

Output: nothing. Exit code 0. No lint hits.

## 2. What I would do differently, section by section

**compiler.md, "What the compiled path cannot compile yet" (line 90).** I would not write a compiled program where an object or trait extends a generic trait at a tuple or arrow type, and an overloaded generic function such as `probe` dispatches on it. I would expect it to die at run time, and I would find its row as R-1300. Limits: I cannot tell which dispatches count, which error the run prints, or what to write instead. No repair history in the change.

**compiler.md, "Natives" (line 135).** I would give every non-private method of a helper class a signature that maps to Fortress. I would leave constructors, static initializers and methods with `byte`, `short` or array types unmapped, since the generator skips them. I would expect an unmapped type of another Java package to fail at the import, and other unmapped types to fail at the generator. Limits: I cannot tell whether "a method with a ... type" means a parameter, the result or either. I cannot tell what "another Java package" is relative to, or how either failure looks. No repair history in the change.

**compiler.md, "The checker's gaps", the Return Type Rule bullet (line 177).** I would expect the checker to refuse a redeclared getter or dotted method, in a type or in an object expression, whose return type breaks the rule against the inherited one. I would no longer check such a pair by hand. Limits: "with each receiver read as the type that declares it" does not tell me which return type must fit which. The change does not say what walk does with the pair, or how to test an object expression on the compiled path. No repair history in the change.

**tests-writing.md, "How a defect is recorded", item 3 (line 87).** For a refused Java import, I would write the ledger row only, with reproducer `none`, and no test. Limits: I cannot tell whether "Java import" means an `import java` that I write or the one that a `builtinPrimitive` binding generates. I cannot tell which JVM "its JVM" is. I cannot tell what to do when a rule settles the defect (item 2). No repair history in the change.

**worktrees.md, "Running the old code" (line 66).** When a walk test imports apis that my worktree adds to `ProjectFortress/test_library/`, I would copy the program and those apis into one folder under my `tmp/` and run the old code there. Limits: the passage says nothing of the components that implement those apis. "Run the program from there" does not say to `cd` there. No repair history in the change.

## 3. The flags

### references/compiler.md

**F1. compiler.md:90.** "With a tuple or an arrow type there, as `Holder[\(String, ZZ32)\]`, ..."
- Kind: a sentence that reads two ways.
- Problem: "there" points three sentences back, to the static argument of an extended generic trait, and the example shows no `extends`. A worker can read it as any static argument of `Holder`, such as a parameter type `Holder[\(String, ZZ32)\]`.
- Confidence: medium.
- Fix: restate: "Where an object or trait extends a generic trait at a tuple or an arrow type, as `object O extends Holder[\(String, ZZ32)\]`, ..."

**F2. compiler.md:90.** "a generic dispatch that reads the static argument dies at run time, as `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)` does"
- Kind: a term not defined where it is used ("generic dispatch", "reads the static argument").
- Problem: a worker cannot tell which calls die: only a call of an overloaded name with a generic declaration that takes `T` from the object's supertype, or also a call of a lone generic function. It must search for the case.
- Confidence: medium.
- Fix: restate, with the case that the writer confirms: "A call of an overloaded function dies at run time where a generic declaration of it takes its static argument from that supertype, as `probe(O, ("a", 1))` does for `probe[\T\](h: Holder[\T\], x: T)` beside `probe(h: Any, x: Any)`."

**F3. compiler.md:90.** "dies at run time ... (ledger R-1300)"
- Kind: a gotcha that the passage leaves out.
- Problem: the passage gives no exception or message, and no form to write instead, unlike the sentence before it ("Write the type in full ..."). A worker who meets the death cannot match it to this passage, and does not know how to avoid it.
- Confidence: medium.
- Fix: name the exception that the run prints, and the form to write instead, if there is one.

**F4. compiler.md:135.** "The wrapper generator wraps every method of a class that it is given ... at the generator otherwise ... that the generator wraps"
- Kind: a term not defined where it is used.
- Problem: the change makes the worker decide which methods "the generator wraps" and where "the generator" fails. The part never says what the wrapper generator is, or when it runs. Only `build-and-caches.md`'s `nativewrapper_cache/` hints at it.
- Confidence: low.
- Fix: define it at its first use: what it makes, for which `import java` (written or generated by a binding), and in which phase or command it runs.

**F5. compiler.md:135.** "every method of a class that it is given, the package-private and protected ones too"
- Kind: a sentence that reads two ways.
- Problem: line 113 says that `import java` binds static methods. A worker can take "every method" as every static method, and leave an instance method with an unmapped type in a helper class.
- Confidence: low.
- Fix: restate: "The wrapper generator wraps every method of a class that it is given, static or not, the package-private and protected ones too."

**F6. compiler.md:135.** "It skips a method declared `private`, a constructor, a static initializer and a method with a `byte`, `short` or array type."
- Kind: a sentence that reads two ways.
- Problem: "a method with a ... type" can mean a parameter type, the result type, or either. A worker with a `byte` parameter and an `int` result cannot tell whether the method is skipped or must map.
- Confidence: medium.
- Fix: restate, with the case that the writer confirms: "... and a method with a `byte`, `short` or array type at a parameter or at its result."

**F7. compiler.md:135.** "It skips ... a method with a `byte`, `short` or array type."
- Kind: a gotcha that the passage leaves out.
- Problem: a worker who writes a helper over a `double[]` for a binding gets a skipped method. The passage does not say that a binding cannot name a skipped method, or what the compile then prints.
- Confidence: low.
- Fix: add one sentence: a binding cannot name a skipped method, and the message that the compile then prints.

**F8. compiler.md:135.** "If a wrapped method has a type with no Fortress counterpart, the whole import fails: at the import for a type of another Java package, as `java.util.List<?>`, and at the generator otherwise."
- Kind: a sentence that reads two ways; detail that changes no action (second question).
- Problem: "another Java package" can mean another than the helper's package or another than `java.lang`. The split "at the import ... at the generator" gives no message, so a worker cannot recognise either failure, and does nothing different for either.
- Confidence: medium.
- Fix: give the message that each failure prints. Otherwise delete the text after "the whole import fails".

**F9. compiler.md:177.** "The checker also applies the rule where a type or an object expression redeclares an inherited getter or dotted method at the same parameter types, with each receiver read as the type that declares it."
- Kind: a sentence that reads two ways.
- Problem: "with each receiver read as the type that declares it" leaves the worker to work out which declaration is more specific, and so which return type must fit which.
- Confidence: medium.
- Fix: restate: "The checker also applies the rule where a type or an object expression redeclares an inherited getter or dotted method at the same parameter types: the redeclared return type must fit the inherited one's."

**F10. compiler.md:177.** "... where a type or an object expression redeclares ..."
- Kind: a gotcha that the passage leaves out.
- Problem: the code generator cannot compile an object expression (line 53). A worker who writes a compiled test of this rule in an object expression hits that wall. The removed text named `fortress typecheck`; the new text names no way to test it.
- Confidence: medium.
- Fix: add: "Test it in an object expression with a `.test` file that has the `typecheck` key and no `compile`."

**F11. compiler.md:177.** the same sentence.
- Kind: a gotcha that the passage leaves out.
- Problem: the bullet's first gap says what walk does ("Walk loads and runs the pair"). This sentence does not. A worker who runs its test on both paths cannot predict walk's answer, or whether to assert it.
- Confidence: low.
- Fix: add one sentence on what walk does with such a pair, or point to `interpreter.md`, "What walk checks", if it says.

### references/tests-writing.md

**F12. tests-writing.md:87.** "A refused Java import is such a defect"
- Kind: a term not defined where it is used; a sentence that reads two ways.
- Problem: this part never says what a Java import is. A worker can read it as an `import java` written in a `.fss` file, which `interpreter.md` says no test uses, or as the import that a `builtinPrimitive` binding generates (`compiler.md`, "Natives"). It cannot tell what "refused" looks like either.
- Confidence: medium.
- Fix: restate: "An `import java` that the compile refuses, written or generated by a `builtinPrimitive` binding (`compiler.md`, "Natives"), is such a defect."

**F13. tests-writing.md:87.** "the refusal stays in its JVM and fails the later compiled tests there"
- Kind: a term not defined where it is used ("its JVM"); a claim that a worker could not check.
- Problem: a worker cannot tell which JVM this is: the one that `junit.sh` or a suite runs the compiled tests in, or the compile's own. It cannot tell whether a lone `.test` run in its own JVM is safe.
- Confidence: medium.
- Fix: restate: "The compiled tests of a suite run in one JVM, and after the refusal every later compiled test in that JVM fails."

**F14. tests-writing.md:87.** "A refused Java import is such a defect" (placed in item 3 only)
- Kind: a sentence that reads two ways; a gotcha that the passage leaves out.
- Problem: "such a defect" can mean "a defect that no gated test can pass while it shows" or "a defect of item 3". A worker whose refused import a rule settles takes item 2, writes the `XXX` test that item 2 asks for, and turns the later compiled tests red.
- Confidence: medium.
- Fix: state the case for items 2 and 3 alike, outside item 3. For example, after the list: "For a Java import that the compile refuses, write the ledger row only, under 2 or 3: a test of it fails the later compiled tests in its JVM."

**F15. tests-writing.md:87.** "Its reproducer, the row's cell that names the test, is `none`"
- Kind: a sentence that reads two ways.
- Problem: after the inserted sentence, "Its" follows the refused import and its JVM, not the ledger row that it named before.
- Confidence: low.
- Fix: restate: "The row's reproducer, its cell that names the test, is `none`, and its notes give the command and its output."

### references/worktrees.md

**F16. worktrees.md:66.** "Then copy the program and its apis into one folder under your `tmp/`"
- Kind: a gotcha that the passage leaves out.
- Problem: `ProjectFortress/test_library/` holds the helper components too (`tests-writing.md`, "Where a test goes"). When the component that implements a new api is new too, a worker who copies only the program and the `.fsi` files gives walk no implementation, and the run fails at load for a reason other than the defect.
- Confidence: high.
- Fix: restate: "Then copy the program, its new apis and the new components that implement them into one folder under your `tmp/`."

**F17. worktrees.md:66.** "and run the program from there"
- Kind: a sentence that reads two ways; a gotcha that the passage leaves out.
- Problem: it can mean `cd` into the folder, or pass the program's path in the folder. Only the first works, because the source path searches the current directory first (`build-and-caches.md`, "Name resolution"). After the `cd`, the example's relative `OLD=explorations/coordinator/tools/old-fortress.sh` and `<worktree>/tmp/old-caches` no longer resolve unless written absolute.
- Confidence: high.
- Fix: restate: "`cd` into that folder, and run the program there by its file name, with absolute paths to `old-fortress.sh`, the base build and the private caches folder. The source path searches the current directory first (`build-and-caches.md`, "Name resolution")."

**F18. worktrees.md:66.** "If the test's apis are new in `ProjectFortress/test_library/`"
- Kind: a gotcha that the passage leaves out.
- Problem: if the worktree changed an api or component that already exists there, and the test uses a declaration that the change added, the old code finds the base's file. The run then fails at load, not at the defect, and the worker may take it as the expected failure.
- Confidence: low.
- Fix: restate: "If the test reads an api or component of `ProjectFortress/test_library/` that your worktree adds or changes, ..."

**F19. worktrees.md:66.** "because it searches the base build's folder"
- Kind: a sentence that reads two ways.
- Problem: "the base build's folder" can read as the base build's root, not its `ProjectFortress/test_library/`.
- Confidence: low.
- Fix: restate: "because it searches the base build's `ProjectFortress/test_library/`."

**F20. worktrees.md:66.** "For a test of the compiled path, pass its `.test` file to `junit`, as above."
- Kind: a gotcha that the passage leaves out (the change makes this sentence incomplete).
- Problem: the new sentences cover a walk test with new apis only. A worker whose compiled test imports an api that is new in `ProjectFortress/test_library/` cannot tell whether `junit` on the old code finds it, or what to do if not.
- Confidence: low.
- Fix: add one sentence on a compiled test whose apis are new there: whether the old code finds them, and what to do if it does not.

## 4. The undefined terms

- "generic dispatch" and "reads the static argument": compiler.md:90.
- "wrapper generator", "the generator": compiler.md:135 (the term is older; the change leans on it).
- "Fortress counterpart" of a Java type, "another Java package": compiler.md:135.
- "refused Java import": tests-writing.md:87.
- "its JVM": tests-writing.md:87.

## 5. The gotchas

- worktrees.md:66: the worker copies only the new apis, not the new components that implement them, and the old code's run fails at load (F16).
- worktrees.md:66: the worker runs the copied program by its path from another directory, or `cd`s there and keeps the relative `$OLD` path, and the old code does not find the apis or the tool (F17).
- worktrees.md:66: the worker meets a changed, not new, `test_library` file, and takes a load failure as the expected failure (F18).
- worktrees.md:66: the worker runs a compiled test with new `test_library` apis on the old code with no guidance (F20).
- tests-writing.md:87: the worker files a refused Java import that a rule settles under item 2, writes an `XXX` test, and turns the later compiled tests red (F14).
- compiler.md:177: the worker writes a compiled test of the rule in an object expression and hits the code generator's wall (F10).
- compiler.md:177: the worker asserts walk's answer for a redeclared getter or dotted method without knowing it (F11).
- compiler.md:135: the worker binds a helper over a `double[]`, which the generator skips (F7).
- compiler.md:90: the worker meets R-1300's run-time death with no message to match and no form to write instead (F3).

## 6. The count

- Flags: 20. High: 2. Medium: 10. Low: 8.
- Lint hits: 0.
