package com.sun.fortress.compiler.runtimeValues;

import com.sun.fortress.runtimeSystem.Naming;

/**
 * The run-time descriptor of BottomType, which no value has and which lies below every type,
 * as a union of no types does.  It stands in the descriptors of other types, as that of a
 * function whose body throws.  The name begins with "RTTI" so that the instantiating class
 * loader leaves it to the system loader.
 */
public final class RTTIbottom extends RTTI {

    public static final RTTI ONLY = new RTTIbottom();

    private RTTIbottom() {
        // BottomType has no Java class; the overrides below never consult this one.
        super(java.lang.Object.class);
    }

    @Override
    public RTTI[] unionMembers() {
        return new RTTI[0];
    }

    @Override
    public boolean runtimeSupertypeOf(RTTI other) {
        return other.unionMembers() != null && super.runtimeSupertypeOf(other);
    }

    @Override
    public String className() {
        return Naming.INTERNAL_BOTTOM;
    }
}
