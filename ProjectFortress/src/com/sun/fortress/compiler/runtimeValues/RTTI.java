/*******************************************************************************
    Copyright 2009,2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicLong;

import com.sun.fortress.runtimeSystem.CompiledName;

public abstract class RTTI {
    
    private static final AtomicLong snCount = new AtomicLong(0);
    
    final Class javaRep;
    
    private final long serialNumber;
    
    public boolean runtimeSupertypeOf(RTTI other) {
        RTTI[] members = other.unionMembers();
        if (members != null) {
            for (RTTI m : members)
                if (!runtimeSupertypeOf(m)) return false;
            return true;
        }
        boolean result =  this.javaRep.isAssignableFrom( other.javaRep );
        // System.err.println(other.toString() + (result ? " <: " : " not<: ")+ this.toString());
        return result;
    }

    /** The types of a union, which lies below each type that all of them lie below; null for any other type. */
    public RTTI[] unionMembers() {
        return null;
    }
    
    public RTTI(Class javaRep) {
        this.javaRep = javaRep;
        this.serialNumber = snCount.getAndIncrement();
    }
    /*
     * Long term, this will need to be done lazily because
     * of issues generating appropriate bytecodes for methods
     * appearing in some generics -- nominal union types will
     * need to be canonicalized to a form that might not be a
     * union, depending upon subtype relations that might depend
     * on this class itself.
     */
    public RTTI(String javaRep) {
        try {
            this.javaRep = Class.forName(javaRep);
        } catch (ClassNotFoundException ex) {
            throw new Error(ex);
        }
        this.serialNumber = snCount.getAndIncrement();
    }
    
    public int hashCode() { return javaRep.hashCode(); }
    
    public String className() {
        return CompiledName.ofClass(javaRep.getName()).text();
    }

    /** The name of each type. */
    protected static List<String> classNames(RTTI[] types) {
        List<String> names = new ArrayList<String>(types.length);
        for (RTTI t : types) names.add(t.className());
        return names;
    }
    
    public long getSN() {
        return this.serialNumber;
    }
    
    public String toString() {
        return serialNumber + ":" + javaRep.getSimpleName();
    }
    
}
