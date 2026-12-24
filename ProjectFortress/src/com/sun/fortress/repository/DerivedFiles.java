/*******************************************************************************
 Copyright 2008,2009, Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.repository;

import com.sun.fortress.compiler.TaggedApiName;
import com.sun.fortress.exceptions.InterpreterBug;

import java.io.IOException;
import java.util.HashMap;
import java.util.Map;

/**
 * A memory in front of the disk, for things that are made from sources.
 */
public class DerivedFiles<T> {
    protected final Map<TaggedApiName, T> cached = new HashMap<TaggedApiName, T>();

    protected final IO<TaggedApiName, T> ioForTaggedApiNames;

    public DerivedFiles(IO<TaggedApiName, T> io) {
        this.ioForTaggedApiNames = io;
    }

    /** What the name stands for, or null where there is none.  Its name says what it was made from, so it is never too old. */
    public T get(TaggedApiName name) {
        T x = cached.get(name);
        if (x == null && ioForTaggedApiNames.has(name)) {
            try {
                x = ioForTaggedApiNames.read(name);
                cached.put(name, x);
            }
            catch (IOException e) {
                /*
                 * A file is written whole or not at all, so this hits only
                 * where one was damaged afterwards.  It is made again.
                 */
                return null;
            }
            catch (RuntimeException e) {
                return null;
            }
        }
        return x;
    }

    public void put(TaggedApiName name, T x) {
        cached.put(name, x);
        try {
            ioForTaggedApiNames.write(name, x);
        }
        catch (IOException e) {
            InterpreterBug.bug("Failed to write " + name);
        }
    }

    public void forget(TaggedApiName name) {
        cached.remove(name);
    }

    public void clear() {
        cached.clear();
    }

}
