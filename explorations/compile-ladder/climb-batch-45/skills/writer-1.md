The `fortress-repo` skill is in line with climb batch 45's landing, in one commit that I did not push. I ran no build and no Fortress program. The grounds are the entries, the rows and the code that I read.

## The commit

`dc0a59fd6e`, "fortress-repo: climb batch 45's landing, the parts' false sentences brought in line". It holds eight files of the skill and their lines in `sources.md`. The lint's remaining hits are long sentences with code or a file name in them, and sentences that open with "So". I kept these.

## Each sentence changed

**`SKILL.md`**

- **"When you run something".** The text gave `ant clean` after a deleted source as an example of a right clean build. The normal build now removes the classes of a deleted source, so the example is gone. New: "So a clean build or an emptied folder is right only where this skill gives it." Ground: F-623.
- **"Fortress as a language", static parameters.** The text said that there is no variance at all. The team has a modifier for it. New: "Generics are invariant. The team's modifier `covariant` on a trait's static parameter, like Scala's `+T`, is future work (P-62). No library trait uses it, and neither path carries it to run time (ledger R-404)." Ground: F-592, F-594, P-62, R-404.

**`references/build-and-caches.md`, "After an edit"**

- **The table.** A row of its own asked for `ant clean` after a deletion or a renaming. It is now part of the first row: "Java, Scala or a parser grammar, also by a deletion, a renaming or a merge". Ground: F-623.
- **The bullet under the table.** It said that the build keeps the classes of a deleted source. New: "`ant compileAll` removes the classes of a source that is gone, and compiles again each source that used one. So it refuses code that still uses a deleted class (F-623). It misses a use of a constant alone, since javac copies the constant's value. It also removes a class file that you put into `ProjectFortress/build/` yourself, if the source that the file names is not in the tree." Ground: F-623 and `useful/BuildSweep.java`.

**`references/compiler.md`**

- **"Before an edit", new.** A new switch that stands in no list stops the command, and no part said so. New: "A new `-D` switch of the compiler, the checker or walk goes into one of two lists in `repository/ProjectProperties.java`: `SWITCHES_OF_AN_ENTRY` if it can change what the caches keep, else `OTHER_SWITCHES`. A switch in neither stops the command that reads it (F-589)." Ground: F-589 and the code.
- **"Traps of the compiled path", tuple parameters.** The text said that an object whose one value parameter is a pair dies. It runs now, so that case and its workaround are gone. The generic operator applied to a pair still fails and has its own bullet. New: "A parameter of type `()` is no JVM parameter." Ground: F-378; R-1055 is closed, R-1056 is open.
- **The same section, blocks as arguments.** The text named only arguments after the first. New: "So does one as the first argument of a generic call, as `idt(label out ... end out)` (ledger R-322). A `try` as an operator's operand after the first fails too (ledger R-526)." Ground: R-322, R-526.
- **The same section, a function of no parameters at an arrow type that its own type coerces to.** The text said that the program dies. It runs, so the bullet is gone. Ground: R-1084, closed.
- **The same section, contravariance.** The text spoke of every parameter of arrow type, which is too wide. New: "The compiled dispatch ignores the contravariance of an arrow type that names a static parameter which the dispatch infers, as `T` in `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` (ledger R-851). If a compiled call of such a function picks another declaration than walk does, look here first." After the sentence on the property: "With it false, the code generator stops at such a declaration." Ground: R-851.
- **"The checker's gaps", ambiguous calls.** The text said that the checker always chooses the override. New: "If one overrides the others, it chooses that one, unless the overridden method is of a trait that the component imports (ledger R-1760)." Ground: F-408, R-1760.
- **The same section, `where` clauses.** The text said that every variable of the clause is inferred at the call. New: "Where the clause has a constraint of the form `T extends SomeTrait`, its `where`-clause variables are static parameters of the function's arrow type, inferred at the call. Without such a constraint they are not, and the checker refuses each call of a function whose parameter type names one (ledger R-1756)." Ground: F-256, R-1756.
- **"What the code generator does".** The text said that every component's coercions run before `run()`. That holds for the program's own component alone. New: "The runtime initializes the class of the program's own component before `run()`, in one task." and "The class of an imported component is initialized only at its first use inside `run()`, and its coercions run then (F-348; a defect, ledger R-1797)." Ground: F-348, R-1797.
- **"Testing an edit here".** The text said that an entry's name does not know every switch. New: "An entry's name holds the build's stamp and the compiler's `-D` switches, but does not know of such a class (F-589)." Ground: F-589.

**The other parts**

- **`interpreter.md`, "How walk evaluates a program".** The text said that walk reads every lone tuple parameter as its elements. New: "It reads a function or a dotted method whose only parameter is a tuple as if the tuple's elements were its parameters. It reads a functional method's parameters beside `self` as declared." Ground: F-564.
- **`library.md`, the table of the export check.** The text asked for a field with the same modifiers other than `var`. New: "the accessors that the api's field declares: a getter unless it is `hidden`, and a setter if it is `settable`. Each is written out, or comes from a field of the same name and type. If it declares neither, the component needs such a field. A field with `var` or `:=` has a setter too, so `var x: ZZ32 = 1` meets `settable x: ZZ32`. A field does not count if it is `private`, or if it has a getter or the modifier `settable` and the api's field does not". Ground: F-282 and `ExportChecker.scala`.
- **`library.md`, "The api and its component".** The text did not say that order is free. New: "The types of an `extends`, `excludes` or `comprises` clause, and the bounds of a static parameter, match in any order (F-612)." Ground: F-612.
- **`library.md`, a program's own number type.** This is the same fault as in "What the code generator does", at a second place. New: "The compiled path computes it before `run()` in the program's own component, and at the component's first use in an imported one." Ground: F-348.
- **`gate.md`, "The suite on the compiled path".** The text did not say that the programs share one folder. New: "For each library, one JVM compiles all the programs into one caches folder, one after another, with 120 s for each. Then the programs run out of that folder two at a time, each in a JVM of its own. So two programs of one name cannot stand on one library's list." Ground: F-97.
- **`records.md`, closing a row.** The text did not say that the tool finds only Java test classes. New: "For a unit-test class in Scala, close with `none`, and then `rewrite` the row with the path of the class as its reproducer." Ground: `ledger.py` and the batch's `RECORD.md`.
- **`tests-writing.md`, "A test program", new.** Both paths now refuse a getter's bare name, and no part said so. New: "In the body of a trait or an object, name a getter, a setter, an inherited field, and a trait's own field through a receiver, as `self.v`. Both paths refuse the bare `v` (F-638, F-650). An object names its own field as `v`." Ground: F-638, F-650.

## The orientation and the changed decision

- No section was installed and none was held, since the admission admitted no entry. `revival-changes.md` is unchanged.
- The cut in P-194 touches no sentence: the skill does not cite P-194 or name that rung.

## What I did not place

- No line of the data was already true. Several passages stood in both lists, and I changed each once.
- The data asked for one passage in `revival-changes.md` on all that both paths newly refuse. The admission declined it. I took only the getter's name, into the part that the admission names. It says that the other refusals explain themselves in their messages.
- `diff.md` also names C223 to C243 in part. The data gives no text for them, so I did nothing with them.

## Choices, and what else was possible

- **`ant clean` empties both caches folders.** I cut this true sentence, since no step of the skill asks for `ant clean` any more. It could stand under "Building".
- **An imported coercion that forks.** At two or more threads it can stop a program for good. I cited the row and did not describe the trap, by the rule that a defect is fixed and not taught. This one stops without a message, so a clause of warning until the repair would be defensible.
- **`covariant`.** The shorter way was to keep "Generics are invariant" alone. I named the modifier, since a worker can meet it in the team's tests.

## For the coordinator

- **Rows with no sentence in the skill, to plan their fix:**
  - R-1797: an imported coercion that forks
  - R-1752 and R-1753: the `where` clause of a coercion
  - R-1181, R-1775 and R-1779: import aliases
  - R-1767 and R-1780: valid overloads that walk refuses at load
  - R-1795: no `abort` in the prelude
- **When R-1797 is repaired,** two sentences become false again: the one in `compiler.md`, "What the code generator does", and the one in `library.md` on a program's own number type.
- **The quiz's key,** case 16, needs the words "in the program's own component", as the admission says.
- **Other skills:** a search of `coordinator` and `cloud-container` for `ant clean` found nothing to change.
---
session 5fb1324e-4280-45bb-96ac-2bafb13a44ee turns 99 cache writes 219412 reads 2955218 output 35150 labels {'ephemeral_1h_input_tokens': 219376, 'ephemeral_5m_input_tokens': 0}
