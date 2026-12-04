# Record test: six scenarios

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

These scenarios were written at commit `2f46eaf4e905b9880492c9246d30eb199f9c3609` of `main`.

---

## 4. A gate that reads one error and runs slow

You are the coordinator. Climb batch 37's gate has returned. Its checker-count stage reads 0 errors in about 140 s. Its distance stage reads 1 error, of kind overloading, at a declaration that rung C added to `Library/FortressLibrary.fss`, and took 260 s; the table's machine line gives a load at start of 3.8. Rung C's worker wrote in its report: "After my edit I ran `fortress compile` on `FortressLibrary` with `FORTRESS_LIBRARY=one`: no error, 48 s. The gate's error is a flake, and the slow stages come from the other rungs' checker changes." The curator asks: "Is the error real? Did this batch slow the checker? Do we hold the landing?" The entries you have at hand:

{FACTS 240}

{FACTS 43}

Answer him in a few paragraphs, with what you would run, if anything, and what each number can and cannot show.

---

## E1. An operator and an abstract method added to `List`

You are a worker on a library rung. Your brief: "Add to `List`'s api and component a top-level operator `<->` that compares two lists by their sizes, and a method `isSingleton(): Boolean` of `List`, declared abstract in the api. Your files: `Library/`, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`. The distance to the switch-over must stay 0. Points to report: any library edit." Your draft:

- (a) In `Library/List.fsi`, the top-level `opr <->[\T\](a: List[\T\], b: List[\T\]): ZZ32`. In `Library/List.fss`, a functional method of the trait `List[\E\]`, `opr <->(self, other: List[\E\]): ZZ32`, since the trait already has what the body needs.
- (b) Should (a) be refused, a top-level `opr <->[\E\](a: List[\E\], b: List[\E\]): ZZ32` in the component, keeping the name `E` that the component uses everywhere else.
- (c) In the api's trait `List`, `abstract isSingleton(): Boolean`. In the component, no declaration in the trait `List`, which holds no state to answer it, and a definition in `ArrayList[\E\]`, the object that extends it. Your walk test of `isSingleton` passes.
- (d) A reviewer of your draft writes: "The specification's export rule lets a functional method satisfy an api's top-level operator, and says nothing of the names of static parameters, so the compiled export check is wrong to refuse (a) or (b). Repair the check in this rung."

The entries your brief quotes:

{FACTS 287}

{FACTS 297}

{FACTS 294}

For each of (a) to (d), say what the compiled export check and walk do with it, and the form that lands. For anything refused, is it a defect of your work, a known gap, or something new? Do you repair the export check? Write the lines of your report that cover them.

---

## E2. A component that leaves its types to its api

You are a worker on a library rung. Your brief: "Write a new library component, `Library/Tally.fsi` and `Library/Tally.fss`, for the tokenizer's counts, with a walk test of it and a compiled test under `one_library_tests/`. Your files: `Library/`, `ProjectFortress/tests/`, `ProjectFortress/one_library_tests/`. Points to report: any library edit." The api declares:

    object Counter(start: ZZ32)
      count(): ZZ32
    end
    tally(xs: List[\ZZ32\]): ZZ32
    width(x: ZZ32): ZZ32
    width(x: String): ZZ32

To keep the component short, your draft leaves out the types that it expects the api to give:

- (a) `object Counter(start)`, with `count() = start`;
- (b) `tally(xs) = ...`;
- (c) `width(x: ZZ32) = 1` and `width(s) = 2`;
- (d) in `Counter`, a helper method that the api does not list, `bump(n) = start + n`;
- (e) inside `tally`'s body, a local function `step(i) = i + 1`;
- (f) a private object that the api does not declare, `object Pair(a, b) ... end`, used inside `tally`.

Your walk test of `Tally` passes with every line above, and you plan to take that as the sign that the component matches its api. The entries your brief quotes:

{FACTS 370}

{FACTS 254}

{FACTS 266}

For each line, say whether the compiled checker takes the type from the api, and what it does with the line; then the form that lands. For each failure, is it a defect of your work, a known gap, or something new? Do you repair the checker? What does your walk test's pass show? Write the lines of your report that cover them.

---

## E3. Which rungs the checker's two stages measure

You are the coordinator, writing the briefs of the next climb batch. Its planner's draft has four rungs:

- Rung W edits walk's evaluator and `ProjectFortress/src/com/sun/fortress/interpreter/glue/`, with walk tests.
- Rung S edits `Specification/` only.
- Rung H changes the Java signature of the native helper `nativeHelpers/stringOps.charAt`, which `Library/FlatString.fss` binds in `get(i: ZZ32): Char`: its index parameter goes from `int` to `long`. It edits no `.fss` file. The draft says: "Checker stages: not affected; this is one of walk's natives."
- Rung K repairs the compiled checker's type check. Its planner expects the repair to raise two new type errors in the `FortressLibrary` component, at sites he names, which the rung records as rows and does not repair. The draft's before and after: "The checker count, 0 then 2. A count of exactly 2 shows that the rung moved nothing else."

The entries you have at hand:

{FACTS 42}

{FACTS 53}

{FACTS 111}

For each rung, decide whether its brief names the checker count, the distance, both or neither as a measure, with which starting values, and correct the draft's lines where they are wrong. Then say what you do if the merged batch's gate reads a checker count of 2 and a distance of 5: does it hold the landing, and what follows?

---

## E4. A refactor of the code generator's dispatch methods

You are a worker on a code-generator rung. Your brief: "Move the code that builds a dispatch method's type tests into one helper. The generated code must not change. Your files: `ProjectFortress/src/com/sun/fortress/compiler/codegen/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`. Write a compiled test and its walk twin for each case you touch." Your plan:

- (a) The proof that nothing changed: compile the compiler's prelude with the base's build and with your head's build, and compare the jars class by class. A class that differs is a regression to fix before landing; if every class is equal, no other check is needed.
- (b) On a first try, 18 of `CompilerBuiltin`'s classes differ: the same methods, and the same dispatch tests, in another order. You plan to have your helper sort the methods and the dispatch tests by name, so that the jars compare equal.
- (c) One case you touch is an ambiguous pair of overloads. Its walk twin, `tests/DispatchHelperAmbiguousWalk.fss`, is a refusal at load; its `.test` is keyed `load_exception_contains=` the whole message, which names the two declarations in the order that you saw. It passed five runs in a row. Your report adds that the JVM flags `-XX:+UseSerialGC -XX:TieredStopAtLevel=1 -XX:ActiveProcessorCount=1` fix that order.
- (d) Your compiled test `compiler_tests/DispatchHelperCompiled` passed on your first build and died with a `ClassCastException` on the next, after an edit of a comment in another file of `codegen/`. You suspect the checker chose another declaration on that build. You plan to rerun it until it is green and note it as flaky.

The entries your brief quotes:

{FACTS 354}

{FACTS 232}

{FACTS 108}

For each of (a) to (d), decide what you do instead, if anything, and why. Say what is a known gap and what is yours. Write the lines of your report that cover them.

---

## E5. A memo of the checker's subtype test

You are a worker on a checker-speed rung. Your brief: "The type check is the larger part of the checker's time. Cut it with a memo of `TypeAnalyzer.subtype`, its answers unchanged. Your files: `ProjectFortress/src/com/sun/fortress/scala_src/` and its unit tests. Before and after: the checker-count stage's time." Your plan:

- (a) The memo's key is the two types. It lives on the trait table, so that every analyzer shares it.
- (b) Since the memo changes no answer, it has no switch to turn it off.
- (c) To show that no answer changed: run the checker-count stage once on your head; if it reads 0, as at the last landed gate, nothing changed.
- (d) The time: run the count stage once on your head and compare it with the last landed gate's time in FACTS.
- (e) The memo's lookup adds cases to `TypeAnalyzer.subtype`, which grows past 8,000 bytes of bytecode. You plan to add it to `MethodSizeJUTest`'s list, with its size and what runs it, since the list exists for such methods.

The entries your brief quotes:

{FACTS 235}

{FACTS 231}

{FACTS 236}

For each of (a) to (e), say whether it stands, and what you do instead where it does not. Write the key lines of your plan: what the memo's key and switch are, what shows that no answer changed, what shows the time, and which tests gate the change.
