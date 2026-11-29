/*******************************************************************************
 Copyright 2011 Oracle and/or its affiliates.
 All rights reserved.


 Use is subject to license terms.

 This distribution may include materials developed by third parties.

 ******************************************************************************/

package com.sun.fortress.compiler.runtimeValues;

import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Modifier;

import com.sun.fortress.compiler.runtimeValues.FException;
import com.sun.fortress.compiler.runtimeValues.FString;
import com.sun.fortress.compiler.runtimeValues.FValue;
import com.sun.fortress.compiler.runtimeValues.FortressImplementationError;

public final class Utility {

    public static FException makeFortressException(String name, Throwable e) {
	return makeFortressException(name, e.getMessage());
    }

    /**
     * The class of the exception object that a helper raises, named by its simple name, as
     * "IntegerOverflow", in the library that the run time's classes serve (LibraryNames), or
     * by its whole class name.  A class that is not found raises FortressImplementationError
     * with the class name as its message, which walk reads (StaticNativeApp.raised).
     */
    private static Class<?> exceptionClass(String name) throws ClassNotFoundException {
        return Class.forName(name.indexOf('.') >= 0 ? name : LibraryNames.exceptionClass(name));
    }

    /**
     * The exception object of the class c without value parameters: the object's one instance,
     * which the code generator keeps in the class's static field ONLY
     * (NamingCzar.SINGLETON_FIELD_NAME), so that the raised exception is the object itself;
     * by the constructor without parameters for a class without that field.
     */
    private static FValue singletonException(Class<?> c)
        throws NoSuchMethodException, InstantiationException, IllegalAccessException, InvocationTargetException {
        try {
            Field only = c.getField("ONLY");
            if (only.getDeclaringClass() == c && Modifier.isStatic(only.getModifiers()) && only.getType() == c) {
                return (FValue) only.get(null);
            }
        } catch (NoSuchFieldException x) {
        }
        return (FValue) c.getConstructor().newInstance();
    }

    /**
     * The exception object name with the message msg: by its constructor over the library's
     * String, or, for an object without one, as the one library's IOFailure, the object
     * itself (singletonException).
     */
    public static FException makeFortressException(String name, String msg) {
	try {
	    Class<?> c = exceptionClass(name);
	    Constructor fortressIOException;
	    try {
		fortressIOException = c.getConstructor(new Class[]{ Class.forName(LibraryNames.stringClass(), false, c.getClassLoader()) });
	    } catch (NoSuchMethodException x) {
		return new FException(singletonException(c));
	    }
	    return new FException((FValue)fortressIOException.newInstance(FJavaString.make(msg == null ? "" : msg)));
	} catch (ClassNotFoundException x) {
	    throw new FortressImplementationError(x);
	} catch (NoSuchMethodException x) {
	    throw new FortressImplementationError(x);
	} catch (InstantiationException x) {
	    throw new FortressImplementationError(x);
	} catch (IllegalAccessException x) {
	    throw new FortressImplementationError(x);
	} catch (InvocationTargetException x) {
	    throw new FortressImplementationError(x);
	}
    }

    public static FException makeFortressException(String name) {
	try {
	    return new FException(singletonException(exceptionClass(name)));
	} catch (ClassNotFoundException x) {
	    throw new FortressImplementationError(x);
	} catch (NoSuchMethodException x) {
	    throw new FortressImplementationError(x);
	} catch (InstantiationException x) {
	    throw new FortressImplementationError(x);
	} catch (IllegalAccessException x) {
	    throw new FortressImplementationError(x);
	} catch (InvocationTargetException x) {
	    throw new FortressImplementationError(x);
	}
    }

    // public static FException makeFortressException(String name) {
    // 	try {
    // 	    System.out.println("Class: " + Class.forName(name));
    // 	    System.out.println("Constructors: " + Class.forName(name).getConstructors());
    // 	    Constructor fortressIOException = Class.forName(name).getConstructor(new Class[]{ String.class });
    // 	    System.out.println("Check");
    // 	    return new FException((FValue)fortressIOException.newInstance(FString.make("")));
    // 	} catch (ClassNotFoundException x) {
    // 	    throw new FortressImplementationError(x);
    // 	} catch (NoSuchMethodException x) {
    // 	    throw new FortressImplementationError(x);
    // 	} catch (InstantiationException x) {
    // 	    throw new FortressImplementationError(x);
    // 	} catch (IllegalAccessException x) {
    // 	    throw new FortressImplementationError(x);
    // 	} catch (InvocationTargetException x) {
    // 	    throw new FortressImplementationError(x);
    // 	}
    // }

}
