<!-- The judge's ruling on climb batch 46's merged tree, sent by the gate: one red line, the class check's NO CLASS: CONST in ofMethod of OpenTypeCallsCompiled. The base writes the same method and dies at the same call (R-1689 at a dotted method), and a new test of rung J only holds it. Decision: repair, of the record and the class check's list alone; nothing of the gate runs again but the class check. -->

# Climb batch 46: the judge's ruling for the gate

Decision: **repair**, on the tree `c2b0374e03`. The compiler, the library and the tests stay as they are. The finding gets its line in the class check's list and its program in the record, and the class check runs again. After that the batch can land.

## Red line 1: `NO CLASS: CONST`, in `ofMethod` of `OpenTypeCallsCompiled`

**Not cleared, and no fault of the batch.** The class check is right: a program that comes to this place dies. The code before the batch writes the same class and dies in the same way. So the line may wait, by `judge-tree.md`, "If the gate sent you".

**What the class says.** `ofMethod(b: AnyBox): ZZ32 = Counter.count(b)` (`ProjectFortress/compiler_tests/OpenTypeCallsCompiled.fss:21`) calls a generic dotted method on a value whose type the checker opens to a type of its own, `E#26`. `CodeGen.emitFindGenericMethodClosure` finds the method's instance by the hash and the text of its static arguments. Where one of them is a type variable, it writes the two as calls of a made-up class `CONST` (`compiler/codegen/CodeGen.java:7696-7699`), and the class loader puts the values in their place when it makes the instance of a template (`runtimeSystem/MethodInstantiater.java:219`). But `ofMethod` is a plain function. Its class is no template, and `E#26` has no value anywhere, so the calls stay as written. That is R-1689 at a dotted method.

**The base writes the same.** Rung J's skeptic compiled the test on the base build. `javap` of that class shows in `ofMethod` the same ten instructions, the same names among them:

    4: invokestatic  Method CONST."\\=hash\\,?OpenTypeCallsCompiled\\%Counter,E#26?":()J
    7: invokestatic  Method CONST."\\=String\\,?OpenTypeCallsCompiled\\%Counter,E#26?":()Ljava/lang/String;

The base's `CodeGen.java:9290-9293` has the same branch.

**A program that makes the call dies on both.** I ran the program of instruction 1 on this tree, on the base build (`old-fortress.sh`) and under walk, each in caches of my own:

    this tree, compiled:  REACHED, then  Caused by: java.lang.NoClassDefFoundError: CONST  at ofMethod(OpenedTypeMethodCall.fss:14)
    the base, compiled:   the same lines
    walk:                 REACHED, 1

**Why it is new to the check.** No other program of the suites has such a call in a plain function: this is the only finding of its kind in all the classes that the gate read. Rung J's skeptic wrote it for another reason: the new check of the tree refused the component, which compiled on the base (`rung-check-of-checked-tree/SKEPTIC.md`, finding 4). It guards that, and its `run()` never comes to `ofMethod`. The test says what it is meant to say and stays.

## What each side had right

- **The gate** was right to call the line red, and right in each thing that it reported of it.
- **Rung J's skeptic** said truly that the base compiles the component and dies at the call. The report names R-1430 for it; the row that describes it is R-1689.
- **The review and the record** (`RECORD.md`, "The review of the merged change") were right that it is R-1689 and no fault of the merge. The program that they ran once was not kept, and the row names none for the dotted method. Instruction 1 mends that.

I read the other results of the gate as well, their logs and the two comparisons. Each log ends in `EXIT=0`, no result file is older than the gate's start, and nothing that the gate reads has changed since. The `rm` that the gate did not repeat has left nothing old in the results.

## The repair: the instructions

1. **The program that dies.** Write `explorations/compile-ladder/climb-batch-46/record/programs/OpenedTypeMethodCall.fss`, as it stands here. It rests on the runs above, so it need not run again.

       (* A generic dotted method called on a value of a trait that lists Box[\E\] where [\E\]: the call opens the value to a type (trait-parameters.tex, section "Where Clauses"). Walk prints 1; compiled, the call dies, NoClassDefFoundError: CONST. *)
       component OpenedTypeMethodCall
       export Executable

       trait AnyBox comprises { Box[\E\] } where [\E\] end
       trait Box[\E\] extends AnyBox
           size(): ZZ32 = 1
       end
       object Full[\E\](item: E) extends Box[\E\] end
       object Counter
           count[\E\](b: Box[\E\]): ZZ32 = b.size()
       end

       ofMethod(b: AnyBox): ZZ32 = Counter.count(b)

       run(): () = do
           println("REACHED")
           println(ofMethod(Full[\ZZ32\](3)))
         end

       end

2. **The row.** `ledger.py rewrite 1689`, with this notes cell and every other cell as it is. The tool took the line on a copy of the ledger, at 1,192 of 1,200 characters. It rests on the row template: the reproducer cell holds one path, so the second program stands in the notes.

       siblings: R-1173, R-1369, R-1430. Seen at c2b0374e03; the code before the call runs. The checker opens the variable at the call and gives it a fresh type; the code generator then names the callee's class, and casts the argument, at that type. At a size, such a call reads the size off the value (`CodeGen.openedSizeCall`); for a type there is no such reading. A generic function's, operator's or dotted method's call so compiles (`compiler_tests/OpenTypeCallsCompiled.test`; `compiler/TreeCheck.java` lists the three as open) and dies. A dotted method's: 'NoClassDefFoundError: CONST', `climb-batch-46/record/programs/OpenedTypeMethodCall.fss`; `link-check/known.tsv` holds the test's.

3. **The class check's list.** Append one line to `explorations/coordinator/tools/link-check/known.tsv`, `R-1689`, a tab, and this pattern:

       ^NO CLASS: CONST\nCONST, in ofMethod of OpenTypeCallsCompiled$

   The `\n` is the two characters, backslash and n: the check looks for the pattern in the finding and the case with a line end between them (`link-check/LinkCheck.java:812`), and `^` alone would not find the second line. I tried it on a copy of the tool, over the classes that `testFast` left: `new: none`, `known: R-1689 2 times, R-1698 6 times, an-XXX-test 9 times, covered once`. The same list still calls the program of instruction 1 new, so the line takes this finding and no other. R-1689 is open, as `test_class_check.py` asks of each line.

4. **The class check once more,** detached, its three parts in this order, each by its command in `gate.md`: `suites`, `models`, `step7`. Their folders stand in the gate's logs. Each has to end in `EXIT=0` with `0 new`; `fast-compiler` then says `new 0` and `known R-1689 2, R-1698 6, an-XXX-test 9, covered 1`, and no part says `NOT MET`. Return it as `stage`, `class check`, and name it in `answered` for line 1.

5. **The plan and the record,** two sentences that this makes stale. In `explorations/coordinator/PLAN.md:106`, "A look at the cause first: R-1689, a value opened to a type, which fails verification." becomes: "A look at the cause first: R-1689, a value opened to a type, which dies at the call. Its gated expected failures are owed, for a function, an operator and a dotted method (`compile-ladder/climb-batch-46/JUDGE-gate.md`); its repair takes its line out of `tools/link-check/known.tsv`, and lets `run()` of `compiler_tests/OpenTypeCallsCompiled.fss` make its three calls." In `RECORD.md`, "The review of the merged change", the sentence on the line owed becomes: "The gate's judge ruled so, and `REPAIR-gate.md` gave the finding its line in `tools/link-check/known.tsv`."

**Not ordered, and why.** To take `ofMethod` out of the test would turn the gate green and lose what the test guards. To write the `CONST` values out for a plain function would only move the death to the next instruction, since no class has `E#26` in its name. The repair of R-1689 has to read the type off the value when the program runs, as `openedSizeCall` does for a size, and it is work of its own (`PLAN.md:106`).

## What runs again

Nothing of the gate but the class check, which the repair runs itself. The repair changes a list that only `link-check.sh` reads, a program under `explorations/`, and the record. No step of the gate compiles, runs or reads any of them.
