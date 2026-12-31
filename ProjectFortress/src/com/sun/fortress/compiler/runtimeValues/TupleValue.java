package com.sun.fortress.compiler.runtimeValues;

/** What the class of every tuple value has, whatever its elements are, for a reader that knows neither their number nor their types. */
public interface TupleValue {
    int size();

    /** The element at the place i, from 0. */
    Object get(int i);
}
