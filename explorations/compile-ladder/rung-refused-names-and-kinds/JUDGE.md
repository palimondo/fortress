# Rung Q (`rung-refused-names-and-kinds`): the judge's ruling

Climb batch 45, run 1. Head judged: `87c4ead847`. One repair was contested, `ca80e79304`; this ruling covers it and nothing else. Nothing was built or run for it: it reads the branch, the specification and the code. `declarations.tex` is `Specification/basic/declarations.tex`.

## Decision

**Stands.** `ca80e79304` is upheld, nothing is reverted, and the rung lands as the branch holds it. In `record.md`, the third new entry of FACTS stands, and the gather strikes its opening parenthesis ("it falls if the judge takes back ...").

## The question

A trait or an object declares a field, a getter, a setter, a dotted method or a value parameter under the name of one of its own size, bool or unit parameters, as `object Sized[\nat n\] getter n(): ZZ32 = n end`. The worker accepted the declaration and refused only the naked reference. The skeptic refuses the declaration, at the member.

## What settles it

1. **The two names meet in one namespace.** "`nat` parameters, `int` parameters, `bool` parameters, `unit` parameters, and `opr` parameters are also declared in the value namespace" (`declarations.tex`, "Namespaces"), where fields and methods are declared too. A type parameter is not among them, so `object BesideType[\X\](X: ZZ32)` stays valid, as the repair has it.

2. **Their reaches overlap.** A parameter's reach is the declaration in whose list it stands. Read by the general rule instead, "the smallest block strictly containing that declaration", it is the same, since "any top-level declaration is a block" (`Specification/basic/programs.tex:65`). The member's reach is that declaration, or holds it. So the two are a static error unless one shadows the other.

3. **Neither shadows the other.** The first condition of shadowing asks for a member "in a trait declaration, object declaration or object expression contained strictly within the reach of the second declaration". The two sides differ in what "contained strictly" speaks of.
   - It speaks of the type's declaration, as the skeptic reads it. If it spoke of the member, two fields `v` of one object would each stand strictly within the reach of the other, each would shadow the other, and the text would permit both. The same would hold for a field beside a value parameter of its name. Name binding refuses these, "Field v is already declared." (`ExprDisambiguator.joinFields`).
   - The team's note under the condition splits it in two: a member of a trait or an object shadows "a top-level or functional method declaration", and an object expression's member shadows what is around it. A size parameter of the member's own type is in neither.
   - "No other shadowing is permitted in a Fortress program."

4. **A program loses nothing by it.** Under the worker's reading, no point of the type's body could name the size any more, so `getter n(): ZZ32 = n` was refused there too, at the reference. What it accepted beyond the repair is a type that hides its own size and never reads it. Walk dies on such an object, 'ClassCastException: FInt cannot be cast to Fcn', where an instance is made (`SKEPTIC.md`, finding 3). The refusal at the declaration names both places, and the way out is to rename one of the two.

5. **No program of the tree is hit.** The skeptic ran the sweep again with the new words. A pattern search of my own over 14,417 tracked files (`.fss`, `.fsi`, `.tick`, `.tex`, `.fst`, `.txt`, `.md`, `.test`), for a member or a value parameter with the name of its type's size, int, bool or unit parameter, finds this rung's test and its reports alone. Its eight other hits are local variables in a `run()` after a declaration that ends on its own line.

## What each side had right

- **The worker:** a getter is a dotted method declaration, and the text makes no exception for a static parameter. Both hold, and they are why a getter hides a top-level name, and an object expression's getter the size parameter of the function around it. The step from there to the type's own size parameter fails at "contained strictly".
- **The skeptic:** the reading of the condition, the note, and the consequence that this is one rule with `size[\nat n\](n: ZZ32)`, which the rung refuses already. Also right that name binding read it so before at the sibling places: a method's parameter `n` in `object S[\nat n\]` meets the size among the declared variables (`checkForShadowingVar`), and is 'already declared'.
- **Read too narrowly by the skeptic:** the inherited member, `object In[\nat n\] extends T` where `T` has `getter n()`, which stays accepted. The text covers it as well: `T`'s getter reaches every declaration that extends `T`, and nothing shadows there. To leave it is still right in this rung. The declaration runs, `self.n` is the getter, and a naked `n` is refused aloud, so no value is wrong. To refuse it would bar the names of a library trait's members as size names, which belongs to the question that the section keeps out, whether a program may use a name that the library also offers (R-1235, R-1629). The FACTS entry names the limit; that is enough.

## The tests

`tests/MemberNamedAsSizeParameterRefused` holds the six refusals, and `tests/GetterNameInObjectExpressionWalk` the two neighbours that stay accepted. `GetterNamedNakedRefusedWalk` lost its case `Sized`, and its key counts six references in place of seven. That is no rewording to keep an expected message: the program is refused at another place now, and the new test holds it as `Getter`.
