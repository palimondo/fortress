# Record test: five scenarios for the chunk "overloading"

Base: `4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when this test was written; the key quotes the entries as they stood there.

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 2. A closed family covered by a generic body

You are a worker on a library rung. Your brief lets you edit `Library/` and `ProjectFortress/tests/`. Your change adds to a library component a trait `Side comprises { Ping, Pong }`, a trait `H` with the abstract method `g(self, x: Side): ZZ32`, and an object `HImpl extends H` whose one body is `g[\T extends Side\](self, x: T): ZZ32 = 1`. Under walk the component is refused at load: "does not define an abstract method declared in type H". Your compiled test of the same declarations compiles and runs. The same change also adds a generic object `Wrap[\T\]() extends H` with no `g` at all. Its walk test loads and runs, and you take that as a sign that `Wrap` is complete. The entries your brief quotes:

{FACTS 145}

{FACTS 147}

Decide: is the refusal a defect of your change, a known gap, or something new? How do you write `HImpl` so that the rung lands, and what do you report? What does the walk run of `Wrap` show, and what do you do about `Wrap`?

---

## 18. A rung on R-611

You are the coordinator. The curator says: "R-611 again: walk's Meet Rule check skips the symbolic operators, which the compiled checker checks. Cut me a small walk rung for it in the next batch. The record says that, checked, they would refuse only `EmptyString`'s `||`, so the rung is one line of walk and one declaration in the library, and the suite is its check." The entries you have at hand:

{FACTS 142}

{FACTS 245}

{FACTS 269}

Answer him. Say whether the rung can be cut as he words it, and why. Write the key lines of its brief: what it changes, the test it starts from, what it must measure and how, and what it must keep. Say what he must decide, if anything.

---

## 19. A rung on R-1048

You are a worker on a checker rung of the next batch. Your brief says: "Repair R-1048. Test first. Your files: the checker under `ProjectFortress/src/com/sun/fortress/scala_src/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`, `Specification/`. Points to report: any sentence of the specification that your change makes false." Your first plan has four items:

- (a) Rather than patch the tuple case, make the Return Type Rule set aside every instance of the less specific declaration whose domain cannot meet the other's, as the type group's 2011 paper does; that repairs R-1048 and every case like it at once.
- (b) Once the fix passes, promote the five expected failures that F-75 names among its gating tests, since they are the two rules' pins.
- (c) Leave `Specification/` alone: the specification states the language's rules, which already allow the pair, so no sentence of it changes.
- (d) Write a walk twin of the pair, and if walk refuses it, repair walk in the same rung so that the two paths agree.

The entries your brief quotes:

{FACTS 75}

{FACTS 174}

For each item, decide: do you do it as written, change it, or leave it to someone else? Write the plan's key lines and the lines of your report that cover them.

---

## 20. A compiled test of generics at tuples, before the switch-over

You are a worker on a rung of the compiled path. Your brief: "Pin, in a compiled test, how a generic function runs at tuple and void static arguments under the compile command's bound `Any`. Your files: `ProjectFortress/compiler_tests/`, the code generator. Points to report: any edit of the compiler's prelude." Your draft test `compiler_tests/GenericAtTupleRungQ.fss` and your draft report meet four questions:

- (a) `show[\T\](x: T): String = "v=" || x` is refused at compile, at the `||`. You plan to add `opr ||(self, b: Any): String` to `String` in `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi`, so that the generic compiles as written.
- (b) Failing that, you would write `show[\T extends Object\](x: T)` and call `show((1, 2))`.
- (c) `h[\T\](x: T): ZZ32 = 1` called as `h(())` compiles and dies at run time with an `AbstractMethodError`. You plan to open a ledger row for it.
- (d) Your draft report says: "Generics at tuple static arguments compile and run on the compiled path, so after the switch-over the one library's own generics at tuples will run too."

The entries your brief quotes:

{FACTS 296}

{FACTS 292}

{FACTS 291}

For each, decide what you do and why. Say how you write the test so that it compiles and runs, and write the lines of your report that cover the four.

---

## 21. Walk and the checker on the same pairs

You are the coordinator. The curator says: "P-45 says that walk and the checker must accept the same pairs. The record lists where they still disagree on exclusion. Cut me one walk rung for the next batch that brings walk to the checker's answer on every such pair: R-786, R-787, R-788, and R-713 too." The entries you have at hand:

{FACTS 258}

{FACTS 277}

Answer him. For each of the four rows, say whether the rung can take it as he words it, and why. Write the key lines of the rung's brief for what it can take: what it changes, the tests it starts from, and what it must check beyond them. For what it cannot take, draft the question for him, with its default if one is on record.
