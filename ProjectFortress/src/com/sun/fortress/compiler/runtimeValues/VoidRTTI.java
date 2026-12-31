package com.sun.fortress.compiler.runtimeValues;

import com.sun.fortress.runtimeSystem.Naming;

abstract public class VoidRTTI extends RTTI {
	
	public static final RTTI ONLY = new FVoid.RTTIc(); // FVoid.RTTIc.ONLY;
	
	public VoidRTTI(Class javaRep) {
		super(javaRep);
	}
	
	public boolean runtimeSupertypeOf(RTTI other) {
        return other instanceof VoidRTTI || super.runtimeSupertypeOf(other);
    }
	
	public String className() {
	    return Naming.SNOWMAN;
	}

}
