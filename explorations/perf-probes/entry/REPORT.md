# Probe `entry`: a call knows its declaration, and one function says where the declaration's code stands

- **Question.** Probe 1 of `explorations/reviews/cleanup-batch-candidates-2026-12-24.md` (section 4): pieces 2, 3 and 9 of its section 1. The checker knows which declaration a call chose and drops it. The code generator then computes in many methods in which JVM method the declaration's code stands, and searches for the declaration again, often by text. The unboxing will give many declarations a second JVM method, so both must stand in one place first.
- **Branch.** `probe/entry`, cut from `e9d133a8ee` (climb batch 44's run 2), with `edd573470` of `main` merged once. The Java and Scala paths below are under `ProjectFortress/src/com/sun/fortress/`.

## 1. What the branch brings

| Commit | Piece | What it brings |
|---|---|---|
| `6b6decdc9` | 2, finished | The tree's field read (`FieldRef`), method call (`MethodInvocation`) and assignment to a field hold the chosen declaration as an `Overloading`: name, type, schema. |
| @@C3 | 3, finished | `compiler/codegen/Entry.java`: one function takes a declaration and an instance, and says in which JVM method its code stands. The writers of methods and the arms of dispatch methods ask it. |
| @@C4 | 9, its first two steps | A reference to a function as a value, and a call of a declaration that an api's cover drops, ask the entry. R-1489, R-1717 and half of R-1420 are repaired by it. |

The rest of piece 9 is a design (section 5).

**How a rung takes it.** Merge the branch, or pick its commits in this order. Pieces 2 and 3 are whole: their rungs repeat nothing, and run the gate. Piece 9's rung starts at step 3 of section 5.2.

**What no rung repeats.** The failures of the new and promoted tests on the old code are quoted in section 6. The byte comparison and its differences are in section 7.

## 2. Piece 2: the chosen declaration in the tree

- `astgen/Fortress.ast`: `FieldRef` and `MethodInvocation` hold `Option<Overloading> overloading`. It replaces their `overloadingType` and `overloadingSchema`. An `Overloading` holds the declaration's unambiguous name, the name as written, its type and its schema, as a function call's candidates do.
- The checker writes it in `Functionals.scala` (`chosenMethod`) for a method call and for a field read, and in `Misc.scala` for an assignment to a field. The desugarer (`DesugaringVisitor.makeAccessor`) hands it on where it turns a field read or an assignment into a call of the getter or the setter.
- The code generator reads the call's type from it. It does not use the name yet: that is piece 9's step 5.

Decisions:

- **The name of a getter that the compiler made from a field**: the name that a declaration at the field's place would have (`NodeFactory.getterUnambiguousName`). The setter's is the same name with `:=` at its end, since a field has one place and two accessors. A name made from the place is what each other declaration has, so nothing new tells names apart.
- **The declaration is the one that the caller sees**: the component's own, under its plain name; or the api's, under its name with the api in front, as an imported function's name already stands in a function call. The caller is compiled against the api alone, and the export check makes the exporting component hold a method at the api's header. So the entry that the caller computes from the api's declaration exists.
- An api's method said its declaring trait but not its api. `index/Method.declaringApi` says it now.

## 3. Piece 3: the entry of a declaration

`Entry.of(declaration, place, instance)` answers the class, the name, the signature, the kind of JVM call, and each JVM parameter and the result as a `Passed`: which parameter of the declaration it is, its descriptor, and its form. The one form today is `BOX`.

- **The declaration** is an `FnNameInfo`, made from a tree node, an index entry, an object or a function expression.
- **The place** is one of four, since one declaration's code can be reached in more than one JVM method: `FUNCTION`, what a call `f(x)` reaches; `METHOD`, what a dotted call reaches in the declaring type; `BODY`, the method that holds the body; `INIT`, an object's constructor.
- **The instance** is the list of static arguments in the order of the static parameters of the entry's class: a type's first, then the declaration's own (`FnNameInfo.statics(place)`). No list means the declaration's own static parameters, as the writer of a template needs. Nothing reads a class name back to find an instance.
- `on` moves a method's entry to a receiver's class, `named` gives it another function's name (a set's), `own` gives the declaration's own method where a dispatch method takes its name, `call` writes the JVM call, and `pushClosure` pushes the function as a value.

**What a set with several members answers** (`OverloadSet.entry`):

- A set with a principal member answers that member's entry under the set's name: the dispatch method stands there.
- A type's set without a principal member has a dispatch method at the join of its members' signatures (`ForTraitOrObject.generateAnOverloadDefinitionInner`).
- A component's set without one answers nothing: it has no JVM method. A call asks for the entry of the member that it chose.
- An overloaded function as a value has one closure for each number of JVM parameters. Where there is more than one number, one object joins them (`runtimeValues/OverloadedFunction`).

**What the unboxing asks of it later** (`explorations/representation-design/01-table-and-codegen.md`, section 4), and where the answer goes:

- A new `Form`, and a second entry beside the boxed one: `Entry.unboxed()`, null where no parameter and no result is flat. It computes each `Passed` from the boxed one's, by position, so the code generator and the class loader can compute the same.
- The instance form and the static form of the design are the places `METHOD` and `BODY`.
- A call asks `entry.unboxed()` of the entry that it has. An arm of a dispatch method does the same with its member's entry.
- A closure's `apply` stays the boxed entry (`pushClosure`).

**What is deleted.** `NamingCzar`'s family of signature functions but two, which piece 10's passes still call (`jvmSignatureFor(Functional, APIName)` and the form that splices a self type in). `OverloadSet`'s nine methods that named an arm's target. In `CodeGen`: `staticBodySig`, `nonCollidingClosureName`, `genericMethodClosureName` in five forms, and each writer's own computation. The four files changed lose about 840 lines and `Entry.java` has @@N.

**Different from the review's text.** `emitRttiField` and `RttiClassAndInterface` compute the signatures of factories of run-time types, which are no declaration's. They stay as they are.

