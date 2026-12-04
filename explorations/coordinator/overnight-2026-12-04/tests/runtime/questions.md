<!-- The scenarios of the test of decisions for the re-sort's chunk "runtime" of the night of 2026-12-04, written from the old entries at the base 4858da4d8: six scenarios, three of 2026-11-24 word for word and three new ones in their form; the key is key.md beside this file. -->

# Record test: six scenarios

The base: `4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` at which these scenarios were written; an entry named below by its number is the entry of that number there.

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 3. A rung on the transaction check of `var` fields

You are the coordinator. The curator says: "R-641 again. The compiled code checks for a transaction at every read and write of an object's `var` field. For the next batch, cut me a rung that stores a `var` field as a plain JVM field and drops the check outside `atomic`. Do the same for walk, so the two paths stay alike." The entries you have at hand:

{FACTS 374}

{FACTS 179}

Answer him. Say whether the rung can be cut now as he words it, and why. If it can be cut in some form, write the key lines of its brief: what it may change, what it must keep, its before and after. Say what he must decide first, if anything.

---

## 7. A rung on `label` and `exit`

You are a worker on a rung of the next climb batch. Your brief says: "Make walk and the compiled path agree on `label` and `exit`: R-1040, R-1041 and R-1042. Follow the specification. Your files: walk's evaluator, the code generator, `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/`." Your first plan is to bring walk to the compiled path's answer in all three rows. The entries your brief quotes:

{FACTS 373}

{FACTS 401}

Before you edit: for each row, is its answer yours to choose in this rung, and on what ground? Which tests change, and how? What else in the record does each answer touch? Write the plan's key lines, and the report lines for anything you do not decide.

---

## 11. Parallel reductions after the switch-over

You are the coordinator. The curator says: "After the switch-over, microGPT runs compiled on the one library. Will its `SUM`s and `DOT`s run in parallel then, and will four threads make a step faster? I am thinking that the first rung of phase 6 should make the reductions fork. And what number do we compare a step with?" The entries you have at hand:

{FACTS 350}

{FACTS 356}

{FACTS 355}

Answer him in a few paragraphs, with the numbers you stand on and how far each can be trusted. Say what the first rung of phase 6 on parallel work should be, if not his.

---

## 18. A one-library run test of varargs calls

You are a worker on a rung of the next climb batch. Your brief says: "Pin the compiled path's varargs calls against the one library with a run test, and write its walk twin. Your files: `ProjectFortress/one_library_tests/`, `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/`. Change no source file of the tree." Your draft program declares `maxOf(x: ZZ32, rest: ZZ32...): ZZ32`, which returns the largest of its arguments; `spread(ys: ZZ32...): ZZ32 = maxOf(1, ys...)`; a trait `Tagger` with two methods, `tag(x: String, rest: ZZ32...): ZZ32`, which counts its integer arguments, and `tag(x: String, y: String): ZZ32`; and an object `T extends Tagger`. You first put the program under `compiler_tests/`, and its compile stopped with 'Can't compile VarArgs yet'. You are also unsure of four lines of its `run`:

- (a) `println(maxOf(3, 9, 4))`;
- (b) `assert(spread(9, 4) = 9, "a spread argument")`, which fails in your walk twin: `maxOf` sees only `1`; you plan to report it as a new walk defect, since you expect the compiled test to pass;
- (c) `assert(T.tag("a", 1, 2) = 2, "the varargs method")`;
- (d) `name: String = "ab:cd"`, then `assert(name[3:] = "cd", "the rest of the name")`.

The entries your brief quotes:

{FACTS 390}

{FACTS 396}

Decide where the test goes and how its `.test` file is keyed. For each of the four lines, say what each path does with it, whether it is a known gap and which, and how you write the line so that the test compiles, runs and passes. Write the lines of your report that cover them.

---

## 19. A speed-up measured against the record's number

You are the coordinator. A worker of a probe in a scratch tree, where nothing lands, changed the code generator so that a mutable `RR64` local that no task and no closure captures is kept in a JVM `double`. Its report says: "(1) `bench1t` now runs in 0.41 s, against the record's 0.74 s: unboxing removed 45 % of the loop's time. (2) The rehearsal's dot loop over two `Array1` of 1,000 `RR64`, which the record times at about 0.8 s compiled, now runs in 0.5 s. Since boxing explains 6 to 7 times of the gap to Java, the rest of that gap is small, and microGPT's kernels will run within a few times of Java once the arrays hold doubles. I propose a rung for the next batch that unboxes every `RR64` local and every array element." The curator asks: "Is the 45 % real? What does (2) show? Do we cut that rung?" The entries you have at hand:

{FACTS 12}

{FACTS 358}

{FACTS 11}

Answer him in a few paragraphs: what each number can and cannot show, what you ask the worker to run, if anything, and what you do with the proposed rung.

---

## 20. A walk test that `fortress typecheck` refuses

You are a worker on a walk rung of the next climb batch, a repair under P-180. Your brief lets you edit walk's evaluator and `ProjectFortress/tests/`. Your test, `tests/VectorNormWalk.fss`, builds a `Vector` of the library and checks its norm; it fails on the base and passes after your fix. To be sure that the test is well typed, you ran `bin/fortress typecheck tests/VectorNormWalk.fss`, which printed 'Vector is undefined.' You draft three steps:

- (a) "The test is ill-typed, since the checker does not know `Vector`: I rewrite it over `Array1`."
- (b) "So that walk's tests are checked from now on, as P-12 wants, I add to this rung a switch that turns the type checking on inside walk, before it interprets a program."
- (c) "I open a ledger row: `fortress typecheck` refuses a type of the library."

The entries your brief quotes:

{FACTS 9}

{FACTS 7}

Decide each of the three. What does the message show about your test, and how would you check the test's types, if at all? Write the lines of your report that cover them.
