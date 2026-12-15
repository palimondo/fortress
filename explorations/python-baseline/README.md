# The scalar-Python microGPT: the Java baseline's twin in bare CPython

`microgpt_flat.py` with `flat_arrays.py` and `flat_data.py` is `java-baseline/` (F-355) ported line for line to plain CPython: floats in lists, plain loops, one thread, the hand-written backward pass over all 16 padded positions, the same Adam and hyperparameters, and the Java's arithmetic order (every sum an explicit loop left to right from 0.0). No NumPy, no `array` module, no C extension. The Java is itself the flat Fortress program `run-c4/src/MicroGptFlat.fss` line for line, so this is the third program of one family: each file, function and statement names the Java one it stands for.

It is the cross-implementation yardsticks' measure of bare CPython at the flat programs' shape and work. Karpathy's `microgpt.py`, the yardsticks' other Python row, differs in method (an autograd graph of scalar `Value` objects) and in work (each document's own positions, 7.3 on average), so it cannot answer that.

`microgpt_flat_quick.py` and `microgpt_flat_check.py` are the 7 and 40 checks of the Java (and Fortress) programs of those names, against the same reference files at the same tolerances; `bench.py` times the step by the pure-Python method of `java-baseline/python-comparison.md`, section 4.

    ./run.sh                 the five-step run, the quick check and the full check
    ./run.sh quick | check   one check
    ./run.sh bench           the step's time: 320 steps, the first 20 dropped, the mean, with the machine lines

The programs run from `run-c4/src`, as the Java and Fortress ones do. The measurement, its validation and machine: `java-baseline/yardsticks-2026-12-15.md`, section 8.
