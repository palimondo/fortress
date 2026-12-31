# link-check: do the compiled classes fit together?

`link-check.sh` reads the class files that a compile or a run left, loads none of them, and lists what the JVM would refuse if a program came to it. A call of a method that does not exist is found today only when a program runs into it. This tool finds it in every class that it reads, called or not. It reports only: its exit is 0 whatever it finds, and 2 if it could not run. The gate runs it by `../class-check.py`, which judges ("The gate's class check", below).

    explorations/coordinator/tools/link-check/link-check.sh CACHES                    # the jars of a caches folder
    explorations/coordinator/tools/link-check/link-check.sh CACHES expanded.jar       # and the classes that a run made
    explorations/coordinator/tools/link-check/link-check.sh -run PROGRAM CACHES       # runs PROGRAM first, and reads what it makes

`-o FILE` writes every case to FILE, one on a line: `new` or its row, the finding, the case in words, and the case in the JVM's names, for `javap`. It needs a built tree, the one that it lies in or the one that `LINK_TREE` names, and takes 5 to 15 seconds for a folder on a busy machine.

## What it lists

- **NO CLASS**, **NO METHOD**, **NO FIELD**: code names a class, a method or a field that is not there.
- **WRONG CALL**: the call and what it calls do not go together, as a call for an interface of a class's method, or an object made of an abstract class.
- **NOT ALLOWED**: the member is private, or not public and of another package, or a final field is written.
- **NO BODY**: an object of the class can be made, and it has no body for a method that an interface above it declares. The line says who calls the method, or that nothing read does.
- **VERIFIER**: the JVM's verifier refuses the method. It is the check by types of the JVM specification, 4.10.1, on the frames that the class file holds.
- **CLASS FILE**: the class file itself is refused, as one that declares a method twice, or a jar cannot be read.

## The report

A clean tree gives a line of counts and `new: none`. A finding of `new` has a line for its kind and member, how often it was met, and its first case. `known` counts the cases that `known.tsv` holds: each by its row of the gap ledger, or as one of a test whose name begins with `XXX`, an expected failure. Each case is looked up for itself, so a new one is named also where the same member has a known one.

### A new finding

1. Find the class: the report's folder has it, and `javap -p -c -cp <its jar> '<the class>'` prints it. `-o` gives the names.
2. Look for its row: `facts-extract.sh 'ledger-find:NoSuchMethodError overload'`, with the words of the finding. Many a new finding is a known defect in a new program.
3. Write a program that comes to that place, and see it die. `programs/` holds those of the first runs. If none can, the finding is right as it is, and that is a rule of `LinkCheck.java`, with its reason, or a line of `known.tsv` that says why.
4. If your change made it, mend your change. If the code before writes the same class, it is a defect of its own: add its row to the gap ledger, unless it has one, and a line to `known.tsv` with the row's number and a pattern that takes this finding and no other.

A line of `known.tsv` goes in the change that repairs its row. What the check meets after that is new, so the gate shows whether the finding is gone. `../test_class_check.py` looks whether each line has an open row.

`right as it is` counts what the rules set aside. Each rule holds only while nothing read calls the thing:

- **An abstract method of a name with ♙.** The code generator writes a declaration `m` twice: `m`, which dispatches, and `m♙`, the declaration's own. An abstract declaration has no body for the second. Only the dispatch method of the same name calls it, in the arm for that declaration, and an earlier arm with the same tests takes every object where a declaration below defines it.
- **An abstract method at a tuple's elements, beside the method at the tuple.** An interface made at a tuple declares its method twice, for a call that passes the tuple and for one that passes its elements (`runtimeSystem/Instantiater.java`). A call passes the elements only where a declaration takes them so, and then the code generator writes the body.
- **A numeral's coercion that reads a number as an object.** `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\])` has a class of its own, whose `v` at `ZZ` has no form there. Each place of a numeral has the body compiled into it, with the numbers put in. The same holds for the class of a task in such a body. Code outside a coercion that names the class is a finding (R-1694).
- **A wrapper of a Java method that is not public.** The wrapper of a Java class wraps every method. An `import java` of one that is not public is refused.

## The classes that a run makes

The class loader makes the class of an instance, such as `Box[\RR64\]`, when a program first uses it, and saves it nowhere. It has a switch for that, so no edit of it was needed: with `-Dfortress.bytecodes.expanded.directory=DIR` in `JAVA_FLAGS`, `fortress run` writes each class that it makes into `DIR/expanded.jar`. `-run` does this. Two runs need two folders, since the name is fixed. Without these classes the tool reads the templates alone: it finds a name that is nowhere, but not a missing body, since most interfaces of a library's object are instances.

## The gate's class check

`../class-check.py LOGS suites`, `models` and `step7` run the check on what a gate has compiled, in `LOGS`, the folder of its logs. Its header says what each part reads, and where in the gate it stands. It is red on each new finding, and on a folder that it could not read. For a batch, `LOGS` is `tmp/gate-batch-<N>`.

To look into a finding later, use what the gate keeps:

    C=explorations/coordinator/tools/link-check/link-check.sh
    $C $L/onelib-jars                                          # the one library
    $C $L/suite-compiled/prelude/root/pristine                 # the compiler's prelude
    $C $L/class-check/fast-compiler                            # the programs of one compiled track of testFast, and its library
    $C $L/class-check/step7-one                                # the programs of the interpreter's suite that step 7 compiled, and the one library
    ( cd $L/microgpt-compiled/run-MicroGptQuick-*/c5/w/src && $OLDPWD/$C -run MicroGptQuick ../../../caches )      # a model program

Outside a gate, `ant testCompiler`, `testLibrary`, `testOneLibrary` and `testPrelude` leave their programs' jars in `ProjectFortress/test-caches/`. A folder there can lack some of the library's jars, which are then given as more arguments: `$C ProjectFortress/test-caches/<folder> default_repository/caches-one/bytecode_cache/*.jar`, with `caches` in place of `caches-one` for the folder of `testPrelude`.

## What it does not see

- An instance that no run made. The report counts its uses as `not checked`. The template of each is looked for, and a template that is nowhere is a finding.
- A class that reflection names, as the class loader's own helpers do.
- A cast that fails, or a call through an interface on an object that does not implement it: the verifier passes both, and the JVM stops at the call.
- A wrong body: a call that leads somewhere, but not where the language says.
- The run time's own Java classes, which are read as a library and not checked.

## Its tests

`python3 explorations/coordinator/tools/link-check/test_link_check.py`, about a minute: classes made by hand (`HandMade.java`), one fault at a time, each reported, and the same classes without the fault, not. `../test_class_check.py` tests the gate's step. The verifier's rules were compared with the JVM itself on 36,000 classes of the one library and of microGPT with one instruction or frame changed: the two gave the same verdict on each, but for one error in a frame's place that has since its own check.
