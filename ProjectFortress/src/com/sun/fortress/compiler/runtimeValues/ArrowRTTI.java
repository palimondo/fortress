/*******************************************************************************
    Copyright 2011, Oracle and/or its affiliates.
    All rights reserved.


    Use is subject to license terms.

    This distribution may include materials developed by third parties.

******************************************************************************/
package com.sun.fortress.compiler.runtimeValues;

import java.util.Arrays;

import com.sun.fortress.runtimeSystem.CompiledName;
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
	     String domain = inputsRTTI.length == 0 ? Naming.SNOWMAN
	         : inputsRTTI.length == 1 ? inputsRTTI[0].className()
	         : CompiledName.spell(Naming.TUPLE_TAG, classNames(inputsRTTI));
	     return CompiledName.spell(Naming.ARROW_TAG, Arrays.asList(domain, outputRTTI.className()));
	 }
	 
}
