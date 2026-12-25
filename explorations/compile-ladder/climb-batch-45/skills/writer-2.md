All 15 flags of the cold read are met, in commit `7080f88f1a`, "fortress-repo: the cold read of climb batch 45's landing". I did not push. I left no flag as it was, but in seven I took another way than the reader proposed, and I say so below. I ran no build and no Fortress program.

## Each flag, by its passage

**`SKILL.md`**

- **"When you run something", the clean build.** A worker would have searched the parts for a clean step that no part gives. New: "So do not clean the build, and empty a folder only where this skill gives that step." Ground: P-211, and a search of the parts.
- **"The caches", what the hash covers.** A worker with a switch turned on would have expected old results, and emptied the folder. The list now ends: "the build, and the switches that can change what the caches keep". Ground: F-589.
- **"Static parameters", `covariant`.** A worker could have thought that the modifier works with care. New: "The team's modifier `covariant` on a trait's static parameter, like Scala's `+T`, does not work yet on either path. The revival finishes it later (P-62, ledger R-404)." I left out the proposed "write none", since the state says it.

**`build-and-caches.md`, "After an edit"**

- **The deleted class.** A worker would have taken a green build as proof that no code at all uses the class, Fortress files included. New: "It refuses Java and Scala code that still uses a deleted class, except code that used only a constant of it, whose value javac has copied (F-623)." The sentence on a class file of one's own in the build folder is gone, since the parts send such a class to a scratch folder.

**`compiler.md`**

- **Tuple parameters.** The text spoke of every tuple parameter, and another passage of only a lone one. A worker would have misread a descriptor. The code spreads only a lone one. New in the traps: "If a declaration's only parameter is a tuple, the method's descriptor in a `VerifyError` lists the tuple's elements as its parameters ("What the code generator does", the roles)." New at the roles: "and one whose only parameter has the type `()` takes none (F-378)". Ground: `Flatten.java` and `CodeGen.addParams`.
- **Blocks as arguments.** "So does one" could be read as if the first argument of a generic call were safe. New: "An `atomic` block or expression, a `try` or a `label` block can fail with a `VerifyError` at class load in two places: as a call's argument after the first, and as the first argument of a generic call (ledger R-322). So can a `try` as an operator's operand after the first (ledger R-526)." The proposed text opened with the workaround. I cut the workaround instead, since a defect is fixed and not taught (P-180). Both rows hold it.
- **Contravariance.** "Look here first" no longer pointed at the dispatch code, and a worker would have tried the switch. New: "The compiled dispatch, `OverloadSet`, ignores contravariance where an arrow type names a static parameter of its declaration (ledger R-851). So a call of `which[\T extends Shape\](f: T -> ZZ32, b: Box[\T\])` can pick another declaration than walk does." I did not take "it is this defect", since another cause is possible.
- **Variables of a `where` clause.** One passage said that such a call is refused, and another that it links. New: "Without such a constraint, the checker refuses each call of a function whose parameter type names a `where`-clause variable (ledger R-1756)." The passage on calls that link now shows its example with the constraint, `where [\nat n\]{U extends {X[\n\]}}`. Ground: R-867 and its test.
- **An override.** A worker would not have known whether the call is refused or runs another method. New: "Where the overridden method stands in a trait that the component imports, it refuses the call all the same (ledger R-1760)." Ground: the row's test.
- **"Testing an edit here".** The text could be read as if every switch gave new entries. New: "The hash in an entry's name does not cover such a class (F-589)."

**The other parts**

- **`library.md`, a program's own number type.** The late run of an imported coercion stood under the curator's decisions, so a worker would have built on a defect. New: "Walk computes it at the place's first run. When the compiled path does: `compiler.md`, "What the code generator does"." I kept walk's half, since `compiler.md` does not have it.
- **`library.md`, a field in an api.** A worker could not tell how the conditions group. New: "a getter, unless the api's field is `hidden`, and a setter, if it is `settable`. Each is written out, or given by a field of the same name and type that is not `private`. A field with `var` or `:=` gives a setter too, so `var x: ZZ32 = 1` meets `settable x: ZZ32`. Where the api's field is `hidden`, the component's is too. Where the api's is not `settable`, the component's can be `var`, but not `settable`". It is longer than the proposal, which left the `var` field open. Ground: `ExportChecker.scala`.
- **`gate.md`, two programs of one name.** The sentence asked nothing of a worker, so it is gone. The next one now reads: "A program whose compile gives something else in that folder than alone shows a defect of the compiler". The list's programs all come from one folder.
- **`interpreter.md`, tuple parameters.** "As declared" could also be read of a varargs parameter. New: "In a functional method, a tuple parameter beside `self` stays one parameter." Ground: F-564 and `MethodClosure.java`.
- **`tests-writing.md`, names that need a receiver.** The exception came last, so a worker would have written `self` everywhere. New: "In the body of an object, its own field can be named bare, as `v`. A getter, a setter, an inherited field and a trait's own field need a receiver, as `self.v`: both paths refuse the bare name (F-638, F-650)."
- **`records.md`, closing a row.** A worker could have written the dotted name. New: "with the path of the class's source file as its reproducer".

**The lint.** It still names eight long sentences and one that opens with "So". I kept them: each holds code, a list or one condition with its result.

## Decisions not taken

- **Other workarounds in "Traps of the compiled path".** Several older bullets still end with one, such as "Write no such call in a compiled program" at R-1056. No flag names them, so I left them. They could all go in one pass by P-180, or stay because `SKILL.md` allows a program to go round a known limit.

## For the coordinator

- **Defects whose fix is to be planned:** R-322 and R-526, blocks as arguments. Their workaround is no longer in the skill.
- **F-378's title is too wide.** It says that "a compiled parameter of a declared tuple type" is passed as its elements. The code does so only for a declaration's one parameter. The skill's false sentence came from that title.
---
session 5fb1324e-4280-45bb-96ac-2bafb13a44ee turns 32 cache writes 41385 reads 1316285 output 13099 labels {'ephemeral_1h_input_tokens': 41375, 'ephemeral_5m_input_tokens': 0}
