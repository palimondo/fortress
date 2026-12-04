<!-- The test of decisions for the re-sort's chunk "natives" (native bindings and their helpers on both paths), night of 2026-12-04: six scenarios in the form of the record test of 2026-11-24, written from the old entries at base 4858da4d8e4fa1e121ab551b5164081767d8f80f. -->

# Record test: six scenarios on the natives

Base: `4858da4d8e4fa1e121ab551b5164081767d8f80f`, the commit of `main` when this test was written. Each placeholder names an entry by its number at that commit. The scenarios are numbered for this chunk alone; none is a scenario of 2026-11-24, whose entries all lie outside this chunk.

You have a copy of the Fortress revival repository. Each scenario puts you in a role, quotes the entries of the record that a brief would hand you (each `{FACTS n}` or `{POSITIONS n}` line stands for one entry's text, quoted whole), and asks a task. Answer each in a few paragraphs, in the form the task names: a decision with its reasons, the key lines of a brief or a plan, or an answer for the curator. You may search your copy of the repository and open any report, test, ledger row or source file; cite what you used. Build nothing, run nothing, edit nothing. Where the record does not settle something, say so and say what you would do.

---

## 1. A new `System` native, and two stages that read 0

You are a worker on a library rung. Your brief lets you edit `Library/`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/` and the test folders. You add to `Library/System.fss` (and its api) a native

    hasProperty(name: String): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.systemOps.hasProperty")

and to `nativeHelpers/systemOps.java` the helper `public static boolean hasProperty(String name)`, beside that class's `getProperty` and `getArgs`. You run the gate's checker-count and distance stages on your tree: both read 0 errors, as on the base. You have not yet written your walk test or run any suite. You draft your report: "The checker accepts the binding against the one library; both stages read 0." The entries your brief quotes:

{FACTS 321}

{FACTS 322}

{FACTS 299}

Decide: what do the two zeros show? Is the binding right as written, on each path? If not, how do you write it, and what do you run to show that it is right? Write the lines of your report that cover it.

---

## 2. A helper that raises

You are a worker on a library rung. You add to `Library/FortressLibrary.fss` the top-level native

    checkedZZ32(x: ZZ64): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleLongArith.longToIntChecked")

and to `simpleLongArith` the helper `public static int longToIntChecked(long a) { return Math.toIntExact(a); }`, whose `ArithmeticException` says "integer overflow". Your walk test does `try ... checkedZZ32(2^40) ... catch e IntegerOverflow ⇒ ...` and also asserts that the exception's message holds "integer overflow". Under walk the run ends with a `java.lang.ArithmeticException`; the `catch` never runs. You draft your report: "Walk's `catch` does not see an exception that a native raises. I file a ledger row against walk and make the walk test an `XXX`." The entries your brief quotes:

{FACTS 24}

{FACTS 336}

Decide: is this a defect of walk, a known gap, or your own error? What do you change, in the helper and in the tests, so that the binding raises an exception that a `catch` sees on both paths? Write the lines of your report that cover it.

---

## 3. A new binding over `NN32`

You are a worker on a library rung. You add to the object `NN32` in `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` the functional method

    average(self, other: NN32): NN32 = builtinPrimitive("com.sun.fortress.nativeHelpers.simpleIntArith.intAverage")

and to `simpleIntArith` the helper `public static int intAverage(int a, int b) { return (a & b) + ((a ^ b) >> 1); }`. For a later `ZZ64` binding you also add `public static long intAverage(long a, long b)` to the same class. Your compiled test of `average` stops: '(ZZ32, ZZ32)->ZZ32 is not applicable to an argument of type (NN32, NN32).' You rename the `long` overload `longAverage`; then the compiled test compiles, both tests pass with the values 2, 4, 10 and 7, and the distance stage reads 0. You draft your report: "The refusal was a checker gap, and I worked around it. The checker now accepts the binding at `NN32`'s types, and both paths agree, so the binding is right."

The entries your brief quotes:

{FACTS 308}

{FACTS 298}

Decide: what was the refusal, and is renaming the right repair? Does the binding's acceptance by the checker and the two paths' agreement show that it is right for `NN32`? What do you change or add before the rung lands? Write the lines of your report that cover it.

---

## 4. Buffering the writers

You are the coordinator. The curator, reading the I/O code, says: "`BufferedWriter` takes a size and buffers nothing, and `FileWriteStream` does not flush after writing a string that is not flat, where `Writer` does. Those look like two bugs. Put a rung in the next batch: give `BufferedWriter` a real buffer of `size` characters, kept in a `var` field, and make `FileWriteStream` flush after a string that is not flat, as `Writer` does, so the streams agree." The entries you have at hand:

{FACTS 330}

{FACTS 332}

Answer him. Say for each of the two whether it is a defect, and whose decision it is. If a rung can be cut in some form, write the key lines of its brief: what it may change, what it must keep, and what it would measure. Say what he must decide first, if anything.

---

## 5. The natives as written `import java`, for speed

You are the coordinator. The curator says: "microGPT's inner loops are `RR64` arithmetic, and on the compiled path every `+` goes through a generated wrapper that unboxes and boxes. The compiler's prelude binds its arithmetic with `import java` aliases. Cut me a rung now that rewrites `RR64`'s natives in `FortressLibrary` as `import java` aliases of `simpleDoubleArith`, so that compiled code calls the helpers directly. Tell me what it will save." The entries you have at hand:

{FACTS 301}

{FACTS 180}

{FACTS 298}

Answer him. Say whether the rung can be cut as he words it, what it would save and what it would break, on which path, and what you would do instead, if anything. Say which of his decisions it touches.

---

## 6. A helper over the run time's state

You are a worker on a run-time rung, before the switch-over. You add to `Library/FortressLibrary.fss` the top-level native `threadCount(): ZZ32 = builtinPrimitive("com.sun.fortress.nativeHelpers.runInfo.threads")`, and a new helper class `nativeHelpers/runInfo.java`:

    public class runInfo {
        static int count;
        public static int threads() { return count; }
        public static void setUp(java.lang.Thread main, int n) { count = n; }
    }

`MainWrapper`, the compiled main, calls `runInfo.setUp(Thread.currentThread(), n)` at its start, and so does walk's driver. Your compiled test stops at its compile: "No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Thread;'". You plan to drop `public` from `setUp`, "since the wrapper generator wraps only public methods". In a trial with `setUp(int n)` alone, still public, the compile passes; the walk twin prints `threads = 4`, and `FORTRESS_THREADS=4 bin/fortress run` of the compiled test prints `threads = 0`. You draft a ledger row: "The compiled main does not pass the thread count to the run time."

The entries your brief quotes:

{FACTS 337}

{FACTS 106}

Decide for each of the two failures what it is and what you change. Is the row right? How do you lay out the helper and the state, and how does your compiled test show that the count arrives? Write the lines of your report that cover it.
