# link-check: do the compiled classes fit together?

`link-check.sh` reads the class files that a compile or a run left, loads none of them, and lists what the JVM would refuse if a program came to it. A call of a method that does not exist is found today only when a program runs into it. This tool finds it in every class that it reads, called or not. It reports only: its exit is 0 whatever it finds, and 2 if it could not run.

    explorations/coordinator/tools/link-check/link-check.sh CACHES                    # the jars of a caches folder
    explorations/coordinator/tools/link-check/link-check.sh CACHES expanded.jar       # and the classes that a run made
    explorations/coordinator/tools/link-check/link-check.sh -run PROGRAM CACHES       # runs PROGRAM first, and reads what it makes

`-o FILE` writes every case to FILE, in the JVM's names, for `javap`. It needs a built tree, the one that it lies in or the one that `LINK_TREE` names, and takes 5 to 15 seconds for a folder on a busy machine.

## What it lists

- **NO CLASS**, **NO METHOD**, **NO FIELD**: code names a class, a method or a field that is not there.
- **WRONG CALL**: the call and what it calls do not go together, as a call for an interface of a class's method, or an object made of an abstract class.
- **NOT ALLOWED**: the member is private, or not public and of another package, or a final field is written.
- **NO BODY**: an object of the class can be made, and it has no body for a method that an interface above it declares. The line says who calls the method, or that nothing read does.
- **VERIFIER**: the JVM's verifier refuses the method. It is the check by types of the JVM specification, 4.10.1, on the frames that the class file holds.
- **CLASS FILE**: the class file itself is refused, as one that declares a method twice, or a jar cannot be read.

## The report

A clean tree gives a line of counts and `new: none`. A finding of `new` has a line for its kind and member, how often it was met, and its first case. `known` counts the findings that a row of the gap ledger holds, or that stand in a test whose name begins with `XXX`, an expected failure. `known.tsv` says which they are; delete a line there when its row closes. A new finding is a defect with a program that dies, or right as it is: write the program first (`programs/` holds those of the first runs), then add a row and a line of `known.tsv`, or a rule.

`right as it is` counts what the rules set aside. Each rule holds only while nothing read calls the thing:

- **An abstract method of a name with ♙.** The code generator writes a declaration `m` twice: `m`, which dispatches, and `m♙`, the declaration's own. An abstract declaration has no body for the second. Only the dispatch method of the same name calls it, in the arm for that declaration, and an earlier arm with the same tests takes every object where a declaration below defines it.
- **An abstract method at a tuple's elements, beside the method at the tuple.** An interface made at a tuple declares its method twice, for a call that passes the tuple and for one that passes its elements (`runtimeSystem/Instantiater.java`). A call passes the elements only where a declaration takes them so, and then the code generator writes the body.
- **A numeral's coercion that reads a number as an object.** `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])` has a class of its own, whose `v` at `ZZ` has no form there. Each place of a numeral has the body compiled into it, with the numbers put in. The same holds for the class of a task in such a body. Code outside a coercion that names the class is a finding (R-1694).
- **A wrapper of a Java method that is not public.** The wrapper of a Java class wraps every method. An `import java` of one that is not public is refused.

## The classes that a run makes

The class loader makes the class of an instance, such as `Box[\RR64\]`, when a program first uses it, and saves it nowhere. It has a switch for that, so no edit of it was needed: with `-Dfortress.bytecodes.expanded.directory=DIR` in `JAVA_FLAGS`, `fortress run` writes each class that it makes into `DIR/expanded.jar`. `-run` does this. Two runs need two folders, since the name is fixed. Without these classes the tool reads the templates alone: it finds a name that is nowhere, but not a missing body, since most interfaces of a library's object are instances.

## What a batch's gate keeps

With `L=tmp/gate-batch-NN`:

    C=explorations/coordinator/tools/link-check/link-check.sh
    $C $L/onelib-jars                                          # the one library and the programs of its tests
    $C $L/suite-compiled/prelude/root/pristine                 # the compiler's prelude
    ( cd $L/microgpt-compiled/run-MicroGptFlatQuick-*/c4/w/src && $OLDPWD/$C -run MicroGptFlatQuick ../../../caches )
    ( cd $L/microgpt-compiled/run-MicroGptAplQuick-*/apl/x/mg && $OLDPWD/$C -run MicroGptAplQuick ../../../caches )
    ( cd $L/microgpt-compiled/run-MicroGptQuick-*/c5/w/src && $OLDPWD/$C -run MicroGptQuick ../../../caches )

The last three run the program again, a few seconds each. Run one at a time, and start each with `nice -n 19` beside other work.

The programs of the compiled suites are worth more than these, since most of them hold one construct each. `ant testFast` compiles them into `ProjectFortress/test-caches/fast-compiler`, `fast-othercompiler`, `fast-library` and `fast-onelibrary`, and `ant testSystem` deletes those folders when it begins. So check them between the two, or keep a copy of each folder's `bytecode_cache` and `nativewrapper_cache`. A folder without the library's jars gives them as more arguments: `$C fast-compiler default_repository/caches/bytecode_cache/*.jar`.

## What it does not see

- An instance that no run made. The report counts its uses as `not checked`. The template of each is looked for, and a template that is nowhere is a finding.
- A class that reflection names, as the class loader's own helpers do.
- A cast that fails, or a call through an interface on an object that does not implement it: the verifier passes both, and the JVM stops at the call.
- A wrong body: a call that leads somewhere, but not where the language says.
- The run time's own Java classes, which are read as a library and not checked.

## Its test

`python3 explorations/coordinator/tools/link-check/test_link_check.py`, about a minute: classes made by hand (`HandMade.java`), one fault at a time, each reported, and the same classes without the fault, not. The verifier's rules were compared with the JVM itself on 36,000 classes of the one library and of microGPT with one instruction or frame changed: the two gave the same verdict on each, but for one error in a frame's place that has since its own check.
