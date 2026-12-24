/*******************************************************************************
    Copyright 2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.runtimeValues;

import com.sun.fortress.runtimeSystem.Naming;

public abstract class ArrowRTTI extends RTTI {

	 final RTTI[] inputsRTTI;
	 final RTTI outputRTTI;
	    
	 public ArrowRTTI(Class javaRep, RTTI[] params) {
		 super(javaRep);
		 if (params.length > 1) {
			 this.inputsRTTI = new RTTI[params.length-1];
			 for (int i = 0; i < params.length-1; i++) this.inputsRTTI[i] = params[i];
			 this.outputRTTI = params[params.length-1];
		 } else { //TODO: when we know how to handle void types, we can put something here, or bomb, or something
			 if (params.length == 1) this.outputRTTI = params[0];
			 else this.outputRTTI = FVoid.RTTIc.ONLY;
			 
			 this.inputsRTTI = new RTTI[0];
		 }
	 }
	 
	 public ArrowRTTI(Class javaRep, RTTI[] inputs, RTTI output) {
		 super(javaRep);
		 inputsRTTI = inputs;
		 outputRTTI = output;
	 }

	 /**
	  * Arrow extension-of test - contravariant in inputs, covariant in output 
	  */
	 public boolean runtimeSupertypeOf(RTTI other) {
		 if (super.runtimeSupertypeOf(other))
			 return true;
	     if (other instanceof Intersection)
	    	 return ((Intersection) other).below(this);
	     if (! (other instanceof ArrowRTTI))
	    	 return false;
	     RTTI[] otherInputsRTTI = ((ArrowRTTI) other).inputsRTTI;
	     if (otherInputsRTTI.length != inputsRTTI.length)
	    	 return false;
	     for (int i = 0; i < inputsRTTI.length; i++) {
	    	 if (! otherInputsRTTI[i].runtimeSupertypeOf(inputsRTTI[i])) //contravariant in inputs
	    		 return false;
	     }
	     if (! outputRTTI.runtimeSupertypeOf(((ArrowRTTI) other).outputRTTI)) //covariant in output
	    	 return false;
	     return true;
	 }
	
	 /* The name of the arrow type where a static argument's name is formed from it
	    (RTHelpers), as the code generator names the type (NamingCzar.makeAnArrowDescriptor):
	    Arrow, not AbstractArrow, which stays the stem of the class of a function value, and its
	    domain one type, the snowman for none and a tuple for several. */
	 public String className() {
	     StringBuilder ret = new StringBuilder(Naming.ARROW_TAG + Naming.LEFT_OXFORD);
	     if (this.inputsRTTI.length == 0) {
	         ret.append(Naming.SNOWMAN);
	     } else if (this.inputsRTTI.length == 1) {
	         ret.append(this.inputsRTTI[0].className());
	     } else {
	         ret.append(Naming.TUPLE_TAG + Naming.LEFT_OXFORD);
	         for (int i = 0; i < this.inputsRTTI.length; i++)
	             ret.append((i == 0 ? "" : Naming.GENERIC_SEPARATOR) + this.inputsRTTI[i].className());
	         ret.append(Naming.RIGHT_OXFORD);
	     }
	     ret.append(Naming.GENERIC_SEPARATOR + outputRTTI.className() + Naming.RIGHT_OXFORD);
	     return ret.toString();
	 }

    /**
     * The run-time type of an overloaded function as a value (OverloadedFunction): below each
     * arrow type that one of its declarations' arrow types is below, and above what is below
     * each of these.  It is a class within this one, so that the class loader that takes this
     * class takes it too (ClassLoadChecker).
     */
    public static final class Intersection extends RTTI {
        private final RTTI[] arrows;

        public Intersection(Class javaRep, RTTI[] arrows) {
            super(javaRep);
            this.arrows = arrows;
        }

        boolean below(ArrowRTTI t) {
            for (RTTI a : arrows)
                if (t.runtimeSupertypeOf(a)) return true;
            return false;
        }

        @Override
        public boolean runtimeSupertypeOf(RTTI other) {
            for (RTTI a : arrows)
                if (!a.runtimeSupertypeOf(other)) return false;
            return true;
        }

        /* As the code generator names the type (NamingCzar.makeBoxedIntersectionName). */
        @Override
        public String className() {
            StringBuilder names = new StringBuilder(Naming.INTERSECTION + Naming.LEFT_OXFORD);
            for (int i = 0; i < arrows.length; i++)
                names.append((i == 0 ? "" : Naming.GENERIC_SEPARATOR) + arrows[i].className());
            return names.append(Naming.RIGHT_OXFORD).toString();
        }
    }
}
